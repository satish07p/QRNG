from key_generator import generate_classical_key, key_to_hex
from encryption import encrypt_message, decrypt_message


key = generate_classical_key(256)

message = "TRANSFER INR 10000"

encrypted = encrypt_message(message, key)

print("Original:")
print(message)

print("\nKey:")
print(key_to_hex(key))

print("\nEncrypted:")
print(encrypted)

decrypted = decrypt_message(
    encrypted["ciphertext"],
    encrypted["nonce"],
    key
)

print("\nDecrypted:")
print(decrypted)