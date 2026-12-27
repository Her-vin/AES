
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from getpass import getpass
import base64

# Accept the secret key
key_text = getpass("Enter your AES secret key: ")

# Convert key into bytes
key = key_text.encode("ascii")

# Validate the key size
if len(key) not in (16, 24, 32):
    raise ValueError(
        "Key must be 16, 24, or 32 ASCII characters."
    )

print("Secret key accepted successfully.")

# Accept plaintext
plaintext = input("Enter your message: ")
plaintext_bytes = plaintext.encode("utf-8")

# Generate a unique nonce
nonce = get_random_bytes(12)

# Create AES-GCM cipher
cipher = AES.new(
    key,
    AES.MODE_GCM,
    nonce=nonce
)

# Encrypt plaintext
ciphertext, tag = cipher.encrypt_and_digest(
    plaintext_bytes
)

# Display encryption results
print("\n--- ENCRYPTION RESULTS ---")
print(
    "Ciphertext:",
    base64.b64encode(ciphertext).decode("ascii")
)
print(
    "Nonce:",
    base64.b64encode(nonce).decode("ascii")
)
print(
    "Authentication tag:",
    base64.b64encode(tag).decode("ascii")
)

# Create a decryption cipher
decrypt_cipher = AES.new(
    key,
    AES.MODE_GCM,
    nonce=nonce
)

# Decrypt and authenticate
decrypted_bytes = decrypt_cipher.decrypt_and_verify(
    ciphertext,
    tag
)

# Convert bytes back into text
decrypted_message = decrypted_bytes.decode("utf-8")

# Display original message
print("\n--- DECRYPTION RESULTS ---")
print("Original message:", decrypted_message)
