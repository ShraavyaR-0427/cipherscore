# CipherScore 🔐

A command-line tool that rates password strength and checks whether a password has appeared in real data breaches, **without ever sending the password over the internet**.

![CipherScore demo](screenshot.png)

## Features
- **Strength score (0-4)** based on entropy (length × log2 of the character pool)
- **Pattern detection**: common passwords, repeated characters, sequences like `123`/`qwerty`, and years
- **Breach check** against hundreds of millions of leaked passwords using the HaveIBeenPwned Pwned Passwords API
- **Privacy-safe** by design: uses k-anonymity, and input is hidden while typing

## How the breach check stays private (k-anonymity)
1. The password is hashed locally with SHA-1.
2. Only the **first 5 characters** of the hash are sent to the API.
3. The API returns every breached hash suffix with that prefix (hundreds of them).
4. CipherScore searches for the matching suffix **locally**.

The server never sees the password or even its full hash.

> **Note on SHA-1:** SHA-1 is broken for collision resistance, but here it is only a lookup key that matches HIBP's dataset. Passwords should never be *stored* with SHA-1. Use a slow, salted hash like bcrypt or Argon2.

## Installation
```bash
git clone https://github.com/ShraavyaR-0427/cipherscore.git
cd cipherscore
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python3 cipherscore.py
```
Type a password (it stays hidden) and press Enter. Press Enter on an empty line to quit.

## What I learned
- Cryptographic hashing and why fast hashes are unsuitable for password storage
- Password entropy and why length beats complexity (NIST SP 800-63B)
- Privacy-preserving API design with k-anonymity
- HTTP requests and error handling in Python

## Disclaimer
For educational use. Only check your own passwords.
