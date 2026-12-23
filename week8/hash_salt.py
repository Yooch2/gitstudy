import hashlib, os

def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()

# 같은 비밀번호는 항상 같은 해시가 나온다
print(sha256("password123"))
print(sha256("password123"))
print(sha256("password123") == sha256("password123"))   # True

# 솔트를 붙이면 같은 비밀번호라도 해시가 달라진다
def hash_with_salt(text):
    salt = os.urandom(16).hex()
    return salt, hashlib.sha256((salt + text).encode()).hexdigest()

s1, h1 = hash_with_salt("password123")
s2, h2 = hash_with_salt("password123")
print(h1)            # 매번 다름
print(h2)            # 매번 다름
print(h1 == h2)      # False
