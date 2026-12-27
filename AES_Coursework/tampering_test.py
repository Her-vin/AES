from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from getpass import  getpass
# Get the secret key
key_text = getpass("Enter your AES key: ")
key = key_text.encode("ascii")

if len(key) not in (16, 24, 32):
    raise ValueError("Key must be 16, 24, or 32 ASCII characters.")

# Accept a message
message = input("Enter your message: ")
plaintext = message.encode("utf-8")

# Generate a unique nonce
nonce = get_random_bytes(12)

# Encrypt the message
cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
ciphertext, tag = cipher.encrypt_and_digest(plaintext)

print("\nENCRYPTION RESULTS")

# Simulate an attacker modifying the ciphertext
tampered_ciphertext = bytearray(ciphertext)

if len(tampered_ciphertext) == 0:
    print("Empty message cannot be modified in this experiment.")
else:
    tampered_ciphertext[0] ^= 1

    print("An attacker has modified the ciphertext.")

    # Attempt to decrypt the modified ciphertext
    decrypt_cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    try:
        recovered_message = decrypt_cipher.decrypt_and_verify(
            bytes(tampered_ciphertext),
            tag
        )
        print("Decrypted message:", recovered_message.decode("utf-8"))

    except ValueError:
        print("\nSECURITY ALERT!")
        print("Authentication failed.")
        print("The ciphertext may have been modified.")
        print("Unauthenticated plaintext was rejected.")
