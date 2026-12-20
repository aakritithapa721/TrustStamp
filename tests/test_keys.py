"""Tests for keys.py. Each test says what it proves."""
import pytest

from truststamp.keys import hash_file, make_key, sign, verify


@pytest.fixture(scope="module")
def key():
    # Generate once, because RSA-3072 key generation is slow.
    return make_key()


def test_valid_signature(tmp_path, key):
    """Proves: an untouched file verifies against its own signature."""
    f = tmp_path / "a.txt"
    f.write_text("hello")
    digest = hash_file(f)
    assert verify(key.public_key(), digest, sign(key, digest))


def test_modified_file_is_detected(tmp_path, key):
    """Proves: changing one letter of the file breaks verification (attack 1)."""
    f = tmp_path / "a.txt"
    f.write_text("hello")
    sig = sign(key, hash_file(f))
    f.write_text("hellx")
    assert not verify(key.public_key(), hash_file(f), sig)


def test_modified_signature_is_detected(tmp_path, key):
    """Proves: a signature with one flipped byte is rejected (attack 2)."""
    f = tmp_path / "a.txt"
    f.write_text("hello")
    digest = hash_file(f)
    sig = bytearray(sign(key, digest))
    sig[0] ^= 1
    assert not verify(key.public_key(), digest, bytes(sig))


def test_wrong_key_is_rejected(tmp_path, key):
    """Proves: a signature made by another key does not verify (impersonation)."""
    f = tmp_path / "a.txt"
    f.write_text("hello")
    digest = hash_file(f)
    mallory = make_key()
    assert not verify(key.public_key(), digest, sign(mallory, digest))