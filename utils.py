import hashlib
import os

def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16).hex()
    hash_obj = hashlib.sha256((salt + password).encode())
    return hash_obj.hexdigest(), salt

def validate_amount(amount):
    try:
        val = float(amount)
        return val if val > 0 else None
    except ValueError:
        return None