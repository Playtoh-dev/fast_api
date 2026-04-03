
import base64
from Crypto.Cipher import AES
import json

def encrypt(data: dict, key: str, iv: str) -> str:
    cipher = AES.new(bytes.fromhex(key), AES.MODE_GCM, bytes.fromhex(iv))
    ciphertext,tag  = cipher.encrypt_and_digest(json.dumps(data).encode("utf-8"))
    return base64.b64encode(ciphertext + tag).decode("utf-8")

def decrypt(enc_data: dict, key: str, iv: str) -> dict:
    raw = base64.b64decode(enc_data)
    ciphertext, tag = raw[:-16], raw[-16:]
    cipher = AES.new(bytes.fromhex(key), AES.MODE_GCM, bytes.fromhex(iv))
    decryptRes =  cipher.decrypt_and_verify(ciphertext, tag).decode("utf-8")
    return json.loads(decryptRes)