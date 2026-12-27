
# AES ENCRYPTION ENGINE
# Using PyCryptodome and AES-GCM

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


# Validate the secret key
def validate_key(key):

    if len(key) not in (16, 24, 32):
        raise ValueError(
            "AES key must be 16, 24, or 32 bytes."
        )


# Encrypt a message
def encrypt_message(plaintext, key):

    validate_key(key)

    # Convert plaintext into bytes
    plaintext_bytes = plaintext.encode("utf-8")

    # Generate a unique 12-byte nonce
    nonce = get_random_bytes(12)

    # Create AES-GCM encryption object
    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=nonce
    )

    # Encrypt and generate authentication tag
    ciphertext, tag = cipher.encrypt_and_digest(
        plaintext_bytes
    )

    return ciphertext, nonce, tag


# Decrypt a message
def decrypt_message(ciphertext, key, nonce, tag):

    validate_key(key)

    # Create AES-GCM decryption object
    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=nonce
    )

    # Decrypt and verify authenticity
    decrypted_bytes = cipher.decrypt_and_verify(
        ciphertext,
        tag
    )

    # Convert bytes back into readable text
    plaintext = decrypted_bytes.decode("utf-8")

    return plaintext
