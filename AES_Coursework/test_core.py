
from getpass import getpass

from aes_core import encrypt_message, decrypt_message

# Accept the secret key
key_text = getpass("Enter your AES key: ")
key = key_text.encode("ascii")

# Accept the message
message = input("Enter your message: ")

# Encrypt
ciphertext, nonce, tag = encrypt_message(message, key)

print("\nEncryption successful!")
print("Ciphertext:", ciphertext.hex())

# Decrypt
try:
    original_message = decrypt_message(
        ciphertext,
        key,
        nonce,
        tag
    )

    print("\nDecryption successful!")
    print("Original message:", original_message)

except ValueError:
    print("Authentication failed!")
