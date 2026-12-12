import os
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
import json

def generate_salt():
    return os.urandom(16)
def derive_key(password: str, salt: bytes):
    so = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=100000)
    key = so.derive(password.encode())
    key2 = base64.urlsafe_b64encode(key)
    return key2
def en(data: str, key: bytes):
    f = Fernet(key)
    token = f.encrypt(data.encode('utf-8'))
    return token.decode('utf-8')
def de(token: str, key: bytes):
    f = Fernet(key)
    dc = f.decrypt(token.encode('utf-8'))
    return dc.decode('utf-8')