import os
import base64

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt_message(message, key):
    aesgcm = AESGCM(key)

    nonce = os.urandom(12)

    ciphertext = aesgcm.encrypt(
        nonce,
        message.encode("utf-8"),
        None
    )

    return {
        "nonce": base64.b64encode(nonce).decode(),
        "ciphertext": base64.b64encode(ciphertext).decode()
    }


def decrypt_message(ciphertext, nonce, key):
    aesgcm = AESGCM(key)

    ciphertext_bytes = base64.b64decode(ciphertext)
    nonce_bytes = base64.b64decode(nonce)

    plaintext = aesgcm.decrypt(
        nonce_bytes,
        ciphertext_bytes,
        None
    )

    return plaintext.decode("utf-8")