import secrets


def generate_classical_key(length_bits=256):
    if length_bits not in (128, 192, 256):
        raise ValueError("Key length must be 128, 192, or 256 bits")

    key = secrets.token_bytes(length_bits // 8)

    return key


def key_to_hex(key):
    return key.hex()
if __name__ == "__main__":
    key = generate_classical_key(256)

    print("Key:", key_to_hex(key))
    print("Key length:", len(key) * 8, "bits")