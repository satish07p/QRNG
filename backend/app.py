from flask import Flask, jsonify, request
from flask_cors import CORS

from classical_rng import generate_secure_random_bits
from key_generator import generate_classical_key, key_to_hex
from randomness_analysis import analyze_bits
from encryption import encrypt_message, decrypt_message
from quantum_rng import generate_quantum_bits


app = Flask(__name__)

# Allow frontend to communicate with this backend
CORS(app)


# ------------------------------
# Home API
# ------------------------------
@app.get("/")
def home():
    return jsonify({
        "message": "QuantumKey Backend is running",
        "status": "success"
    })


# ------------------------------
# Step 43: Generate Classical Key
# ------------------------------
@app.post("/api/classical-key")
def classical_key():
    data = request.get_json(silent=True) or {}

    length = data.get("length", 256)

    if length not in (128, 192, 256):
        return jsonify({
            "error": "Key length must be 128, 192, or 256 bits"
        }), 400

    bits = generate_secure_random_bits(length)
    key = generate_classical_key(length)
    analysis = analyze_bits(bits)

    return jsonify({
        "source": "classical",
        "key_length": length,
        "bits": bits,
        "key": key_to_hex(key),
        "analysis": analysis
    })

@app.post("/api/quantum-key")


def quantum_key():

    data = request.get_json(silent=True) or {}

    length = data.get("length", 256)

    if length not in (128, 192, 256):
        return jsonify({
            "error": "Key length must be 128, 192, or 256 bits"
        }), 400

    try:
        bits = generate_quantum_bits(length)

        # Convert generated bits to bytes
        key = int(bits, 2).to_bytes(length // 8, "big")

        analysis = analyze_bits(bits)

        return jsonify({
            "source": "quantum_simulator",
            "key_length": length,
            "bits": bits,
            "key": key_to_hex(key),
            "analysis": analysis
        })

    except Exception as error:

        return jsonify({
            "error": str(error)
        }), 500



# ------------------------------
# Step 44: Analyze Random Bits
# ------------------------------
@app.post("/api/analyze")
def analyze():
    data = request.get_json(silent=True) or {}

    bits = data.get("bits", "")

    if not bits:
        return jsonify({
            "error": "Bit sequence is required"
        }), 400

    try:
        analysis = analyze_bits(bits)

        return jsonify({
            "source": "user_input",
            "analysis": analysis
        })

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400


# ------------------------------
# Step 45: Encrypt Message
# ------------------------------
@app.post("/api/encrypt")
def encrypt():
    data = request.get_json(silent=True) or {}

    message = data.get("message", "")
    key_hex = data.get("key", "")

    if not message:
        return jsonify({
            "error": "Message is required"
        }), 400

    if not key_hex:
        return jsonify({
            "error": "Key is required"
        }), 400

    try:
        key = bytes.fromhex(key_hex)

        if len(key) not in (16, 24, 32):
            return jsonify({
                "error": "Key must be 128, 192, or 256 bits"
            }), 400

        encrypted = encrypt_message(message, key)

        return jsonify({
            "status": "success",
            "original_message": message,
            "nonce": encrypted["nonce"],
            "ciphertext": encrypted["ciphertext"]
        })

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400


# ------------------------------
# Step 46: Decrypt Message
# ------------------------------
@app.post("/api/decrypt")
def decrypt():
    data = request.get_json(silent=True) or {}

    ciphertext = data.get("ciphertext", "")
    nonce = data.get("nonce", "")
    key_hex = data.get("key", "")

    if not ciphertext:
        return jsonify({
            "error": "Ciphertext is required"
        }), 400

    if not nonce:
        return jsonify({
            "error": "Nonce is required"
        }), 400

    if not key_hex:
        return jsonify({
            "error": "Key is required"
        }), 400

    try:
        key = bytes.fromhex(key_hex)

        if len(key) not in (16, 24, 32):
            return jsonify({
                "error": "Key must be 128, 192, or 256 bits"
            }), 400

        decrypted = decrypt_message(
            ciphertext,
            nonce,
            key
        )

        return jsonify({
            "status": "success",
            "decrypted_message": decrypted
        })

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    except Exception:
        return jsonify({
            "error": "Decryption failed. Check the key, nonce, and ciphertext."
        }), 400


# ------------------------------
# Run Flask Server
# ------------------------------
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )