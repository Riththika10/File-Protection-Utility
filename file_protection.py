

import os
import sys
import base64
import hashlib
import argparse

from pathlib import Path
from getpass import getpass

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


# Security settings
ITERATIONS = 600_000
SALT_SIZE = 16


def derive_key(password, salt):
    """Generate a secure Fernet key using PBKDF2HMAC."""

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS
    )

    key = kdf.derive(password.encode("utf-8"))

    return base64.urlsafe_b64encode(key)


def sha256_hash(file_path):
    """Calculate SHA-256 hash of a file."""

    digest = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            digest.update(chunk)

    return digest.hexdigest()


def encrypt_file(input_file, output_file, password):
    """Encrypt a file using Fernet."""

    salt = os.urandom(SALT_SIZE)

    key = derive_key(password, salt)

    fernet = Fernet(key)

    with open(input_file, "rb") as file:
        original_data = file.read()

    encrypted_data = fernet.encrypt(original_data)

    # Store salt at the beginning of encrypted file
    with open(output_file, "wb") as file:
        file.write(salt + encrypted_data)

    print("\nFile encrypted successfully!")
    print("Encrypted file:", output_file)
    print("Original SHA-256:", sha256_hash(input_file))


def decrypt_file(input_file, output_file, password):
    """Decrypt a file using Fernet."""

    with open(input_file, "rb") as file:
        stored_data = file.read()

    if len(stored_data) <= SALT_SIZE:
        print("Error: Invalid encrypted file.")
        return

    # Extract salt and encrypted content
    salt = stored_data[:SALT_SIZE]
    encrypted_data = stored_data[SALT_SIZE:]

    key = derive_key(password, salt)

    fernet = Fernet(key)

    try:
        decrypted_data = fernet.decrypt(encrypted_data)

    except InvalidToken:
        print("Error: Wrong password or corrupted encrypted file.")
        return

    # Create output only after successful decryption
    with open(output_file, "wb") as file:
        file.write(decrypted_data)

    print("\nFile decrypted successfully!")
    print("Decrypted file:", output_file)
    print("Decrypted SHA-256:", sha256_hash(output_file))


def main():

    parser = argparse.ArgumentParser(
        description="Password-based File Protection Utility"
    )

    parser.add_argument(
        "command",
        choices=["encrypt", "decrypt"],
        help="Choose encryption or decryption"
    )

    parser.add_argument(
        "input",
        help="Input file path"
    )

    parser.add_argument(
        "output",
        help="Output file path"
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    # Check input file
    if not input_path.is_file():
        print("Error: Input file does not exist.")
        return

    # Prevent input and output from being the same
    if input_path.resolve() == output_path.resolve():
        print("Error: Input and output files must be different.")
        return

    # Prevent overwriting existing files
    if output_path.exists():
        print("Error: Output file already exists. Choose another name.")
        return

    # Securely request password
    password = getpass("Enter password: ")

    if not password:
        print("Error: Password cannot be empty.")
        return

    if args.command == "encrypt":

        encrypt_file(input_path, output_path, password)

    elif args.command == "decrypt":

        decrypt_file(input_path, output_path, password)


if __name__ == "__main__":
    main()
