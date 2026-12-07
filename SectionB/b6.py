import hashlib
import os
import hmac


def hash_password(password):
    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        100000
    )

    return salt.hex() + "$" + password_hash.hex()


def verify_password(password, saved):
    salt_hex, hash_hex = saved.split("$")

    salt = bytes.fromhex(salt_hex)
    saved_hash = bytes.fromhex(hash_hex)

    new_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        100000
    )

    return hmac.compare_digest(new_hash, saved_hash)


password = "hello123"

saved = hash_password(password)

print("Saved password:", saved)
print("Correct password:", verify_password("hello123", saved))
print("Wrong password:", verify_password("wrong123", saved))


'''
    1.Protection if table gets leaked 
    2. Protection if database gets attacked 

'''