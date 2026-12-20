"""keys.py - Layer 2 (Crypto): hashing, RSA key generation, signing, verifying.

Uses the `cryptography` library only. No home-made crypto.
"""
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa, utils

# RSA-PSS: randomized signature padding, stronger than PKCS#1 v1.5.
PSS = padding.PSS(
    mgf=padding.MGF1(hashes.SHA256()),
    salt_length=padding.PSS.MAX_LENGTH,
)


def make_key():
    """Create an RSA-3072 private key (the public key is inside it)."""
    return rsa.generate_private_key(public_exponent=65537, key_size=3072)


def hash_file(path):
    """Return the SHA-256 fingerprint (32 bytes) of a file.

    The file is read in 64 KB chunks, so a huge file never fills memory.
    """
    h = hashes.Hash(hashes.SHA256())
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.finalize()


def sign(private_key, digest):
    """Sign a SHA-256 digest with RSA-PSS. Returns the signature bytes."""
    return private_key.sign(digest, PSS, utils.Prehashed(hashes.SHA256()))


def verify(public_key, digest, signature):
    """Return True if the signature is valid for this digest, else False."""
    try:
        public_key.verify(signature, digest, PSS, utils.Prehashed(hashes.SHA256()))
        return True
    except InvalidSignature:
        return False