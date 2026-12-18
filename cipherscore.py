import hashlib

def sha1_hex(password):
    data = password.encode("utf-8")     # text -> bytes (hashing needs bytes)
    digest = hashlib.sha1(data)         # compute the SHA-1 hash
    return digest.hexdigest().upper()   # readable hex, uppercase to match HIBP

print(sha1_hex("password"))