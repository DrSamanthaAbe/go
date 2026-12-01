#!/usr/bin/env python3
"""Encrypt a JSON file for the closer link page (go.actuallysleeping.com/closer/).
Usage: closer_encrypt.py <plain.json> <out.json>
Uses only the PUBLIC key below; nothing secret lives in this file."""
import sys, json, os, base64, hashlib
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
PUB_B64 = "BMin2s4NAXefXZBSKgi1zkXZn/Q3ynukfl1IWyXYDpcgDK9LsGY0rcQxECYjC5wOzIdue4m4sYhKCN9S19A9iU0="
def b64(b): return base64.b64encode(b).decode()
def encrypt(plain: bytes) -> dict:
    pub = ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256R1(), base64.b64decode(PUB_B64))
    eph = ec.generate_private_key(ec.SECP256R1())
    shared = eph.exchange(ec.ECDH(), pub)
    key = hashlib.sha256(shared).digest()
    iv = os.urandom(12)
    ct = AESGCM(key).encrypt(iv, plain, None)
    epk = eph.public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)
    return {"v": 1, "epk": b64(epk), "iv": b64(iv), "ct": b64(ct)}
if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    data = json.load(open(src))            # validates it is JSON
    blob = encrypt(json.dumps(data, separators=(",", ":")).encode())
    json.dump(blob, open(out, "w"))
    print("wrote", out, len(blob["ct"]), "b64 chars")
