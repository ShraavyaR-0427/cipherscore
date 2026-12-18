import hashlib
import math
import re
import requests
import getpass

COMMON = ["password", "123456", "qwerty", "admin", "letmein", "iloveyou", "welcome"]


def sha1_hex(password):
    return hashlib.sha1(password.encode("utf-8")).hexdigest().upper()


def char_pool(password):
    pool = 0
    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(not c.isalnum() for c in password):
        pool += 32
    return pool


def entropy_bits(password):
    pool = char_pool(password)
    if pool == 0:
        return 0
    return len(password) * math.log2(pool)


def find_patterns(password):
    warnings = []
    lower = password.lower()
    if lower in COMMON:
        warnings.append("This is one of the most common passwords")
    for i in range(len(password) - 2):
        if password[i] == password[i + 1] == password[i + 2]:
            warnings.append("Has the same character 3 times in a row")
            break
    for seq in ["123", "abc", "qwerty"]:
        if seq in lower:
            warnings.append("Contains an easy sequence like " + seq)
    if re.search(r"(19|20)\d\d", password):
        warnings.append("Contains a year, which is easy to guess")
    return warnings


def check_strength(password):
    bits = entropy_bits(password)
    if bits < 28:
        score = 0
    elif bits < 36:
        score = 1
    elif bits < 60:
        score = 2
    elif bits < 80:
        score = 3
    else:
        score = 4
    warnings = find_patterns(password)
    if password.lower() in COMMON:
        score = 0
    elif warnings:
        score = max(score - 1, 0)
    if len(password) < 12:
        warnings.append("Use at least 12 characters")
    return score, round(bits, 1), warnings

def pwned_count(password):
    full_hash = sha1_hex(password)
    prefix = full_hash[:5]
    suffix = full_hash[5:]

    url = "https://api.pwnedpasswords.com/range/" + prefix
    response = requests.get(url, headers={"User-Agent": "CipherScore"}, timeout=10)
    response.raise_for_status()

    for line in response.text.splitlines():
        hash_suffix, count = line.split(":")
        if hash_suffix == suffix:
            return int(count)
    return 0


LABELS = ["Very weak", "Weak", "Fair", "Strong", "Very strong"]


def report(password):
    score, bits, warnings = check_strength(password)
    print()
    print("Strength:", LABELS[score], f"({score}/4, {bits} bits of entropy)")

    try:
        count = pwned_count(password)
        if count > 0:
            print(f"BREACHED: seen {count:,} times in data leaks. Do not use it!")
        else:
            print("Not found in any known breach.")
    except requests.RequestException:
        print("Could not reach HaveIBeenPwned (check your internet).")

    for w in warnings:
        print(" -", w)
    print()


def main():
    print("CipherScore: password strength and breach checker")
    print("Press Enter on an empty line to quit.\n")
    while True:
        password = getpass.getpass("Password: ")
        if password == "":
            break
        report(password)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBye!")