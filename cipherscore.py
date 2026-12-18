import hashlib

def sha1_hex(password):
    data = password.encode("utf-8")  
    digest = hashlib.sha1(data)        
    return digest.hexdigest().upper()  

print(sha1_hex("password"))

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

print(char_pool("abc"))  
print(char_pool("aB3$"))   