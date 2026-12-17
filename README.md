

\# File Protection Utility



\## Project Overview

File Protection Utility is a Python-based application that encrypts and decrypts files using password-based encryption.



It helps protect files from unauthorized access by requiring a password to encrypt and restore files.



\## Features

\- Password-based file encryption and decryption.

\- Uses PBKDF2HMAC with SHA-256 key derivation.

\- Uses a random 16-byte salt.

\- Uses 600,000 PBKDF2 iterations.

\- Uses Fernet authenticated encryption.

\- Password input is hidden using getpass.

\- Detects incorrect passwords.

\- Prevents overwriting existing output files.

\- Verifies file integrity using SHA-256 hashes.



\## Technologies Used

\- Python 3

\- Cryptography library

\- PBKDF2HMAC

\- Fernet

\- SHA-256



\## Installation



Install the required library:



```bash

py -m pip install cryptography

```



\## How to Run



\### Encrypt a file



```bash

py file\_protection.py encrypt sample.txt sample.txt.encrypted

```



Enter your password when prompted.



\### Decrypt a file



```bash

py file\_protection.py decrypt sample.txt.encrypted restored\_sample.txt

```



Enter the same password used during encryption.



\## How It Works



1\. The program asks the user for a password.

2\. It generates a random 16-byte salt.

3\. PBKDF2HMAC with SHA-256 derives a secure key from the password and salt.

4\. Fernet encrypts the original file.

5\. The salt is stored at the beginning of the encrypted file.

6\. During decryption, the program extracts the salt and derives the key again.

7\. If the password is correct, the original file is restored.

8\. If the password is incorrect, decryption fails and no output file is created.



\## Testing and Results



\### Text File Test



Original SHA-256:



`3a4743eadc7f42a98696dcec230573a15862220d72ad37b3fc4f2e66af7baee2`



Decrypted SHA-256:



`3a4743eadc7f42a98696dcec230573a15862220d72ad37b3fc4f2e66af7baee2`



Result: MATCH



\### Image File Test



Original SHA-256:



`7e18d5cbe6b5b7c59d9d449839d614816893f049e5f927b67d1e3a46696c53b3`



Decrypted SHA-256:



`7e18d5cbe6b5b7c59d9d449839d614816893f049e5f927b67d1e3a46696c53b3`



Result: MATCH



\### Wrong Password Test



The program displays:



`Error: Wrong password or corrupted encrypted file.`



The decrypted output file is not created when an incorrect password is entered.



\## Conclusion



The File Protection Utility successfully encrypts and decrypts text and image files using password-based encryption. SHA-256 hash comparison confirms that the restored files are identical to the original files.



