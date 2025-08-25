import os, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

MASTER_KEY = base64.b64decode(os.environ["MASTER_KEY_BASE64"])  # 32 bytes

def _gcm_encrypt(key: bytes, plaintext: bytes, aad: bytes = b""):
    aes = AESGCM(key)
    nonce = os.urandom(12)
    ct = aes.encrypt(nonce, plaintext, aad)
    return nonce, ct

def _gcm_decrypt(key: bytes, nonce: bytes, ciphertext: bytes, aad: bytes = b""):
    aes = AESGCM(key)
    return aes.decrypt(nonce, ciphertext, aad)

def encrypt_secret(plaintext: dict) -> tuple[str,str,str]:
    import json
    dek = os.urandom(32)
    n1, ct = _gcm_encrypt(dek, json.dumps(plaintext).encode())
    # wrap DEK with master key; AAD can be b"DEK"
    n2, wrapped = _gcm_encrypt(MASTER_KEY, dek, b"DEK")
    return base64.b64encode(wrapped).decode(), base64.b64encode(n1).decode(), base64.b64encode(ct).decode()

def decrypt_secret(wrapped_b64: str, nonce_b64: str, ciphertext_b64: str) -> dict:
    import json
    wrapped = base64.b64decode(wrapped_b64)
    dek = _gcm_decrypt(MASTER_KEY, b"\x00"*0, wrapped, b"DEK")  # nonce is inside `wrapped` output; we need to store it too
