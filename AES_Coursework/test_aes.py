# Import the AES module from PyCryptodome 
from Crypto.Cipher import AES
# Display a confirmation message
print("AES library imported successfully.")

# Display the AES block size
print("AES block size:", AES.block_size, "bytes")

# Display supported AES key sizes
print("Supported key sizes:", AES.key_size)