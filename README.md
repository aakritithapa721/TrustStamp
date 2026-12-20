# TrustStamp

**TrustStamp: A PKI-Based Cryptographic Framework for Tamper-Proof Document Timestamping and Secure Verification**

This tool ensures every document is proven authentic, unchanged, and timestamped by a trusted notary using PKI certificates, digital signatures, and hybrid encryption. It is demonstrated against attacks such as tampered files, fake certificates, and replayed logins, with a use case of timestamping exam papers and thesis submissions.

## Status
Work in progress (coursework for ST6051CEM Practical Cryptography).

## Requirements
- Python 3.10 or newer
- Git

## Install
```bash
git clone https://github.com/aakritithapa721/TrustStamp.git
cd TrustStamp
python -m venv venv
venv\Scripts\activate        # Windows (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
pip install -e .
```

## Usage
Commands will be added as each feature is built.

## Tests
```bash
pytest
```

## Dependencies
- cryptography (cryptographic primitives)
- Flask (notary server)
- pytest (testing)

A full version and licence table will be added in `DEPENDENCIES.md`.

## Licence
MIT. See the `LICENSE` file.