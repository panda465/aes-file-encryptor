from cryptography.fernet import Fernet

# Generate and save key
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("Encryption key generated.")

# Load key
def load_key():
    return open("secret.key", "rb").read()

# Encrypt file
def encrypt_file(file_name):
    key = load_key()
    fernet = Fernet(key)

    with open(file_name, "rb") as file:
        original = file.read()

    encrypted = fernet.encrypt(original)

    with open("encrypted.bin", "wb") as encrypted_file:
        encrypted_file.write(encrypted)

    print("File encrypted successfully.")

# Decrypt file
def decrypt_file():
    key = load_key()
    fernet = Fernet(key)

    with open("encrypted.bin", "rb") as encrypted_file:
        encrypted = encrypted_file.read()

    decrypted = fernet.decrypt(encrypted)

    with open("decrypted_sample.txt", "wb") as decrypted_file:
        decrypted_file.write(decrypted)

    print("File decrypted successfully.")

print("=" * 50)
print("      AES File Encryption Tool")
print("=" * 50)

print("\n1. Generate Key")
print("2. Encrypt File")
print("3. Decrypt File")

choice = input("\nEnter your choice: ")

if choice == "1":
    generate_key()

elif choice == "2":
    encrypt_file("sample.txt")

elif choice == "3":
    decrypt_file()

else:
    print("Invalid choice.")