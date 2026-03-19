#!/usr/bin/env python3
"""
Monkey patch to replace ed25519 with PyNaCl for near-api-py
"""

import base58
import nacl.signing
import nacl.encoding

# Monkey patch the ed25519 module
class MockSigningKey:
    def __init__(self, secret_key):
        self._signing_key = nacl.signing.SigningKey(secret_key)
    
    def sign(self, message):
        return self._signing_key.sign(message).signature
    
    def get_verifying_key(self):
        return MockVerifyingKey(self._signing_key.verify_key)

class MockVerifyingKey:
    def __init__(self, verify_key):
        self._verify_key = verify_key
    
    def to_bytes(self):
        return self._verify_key.encode()

# Create a mock ed25519 module
class MockEd25519:
    def SigningKey(self, secret_key):
        return MockSigningKey(secret_key)

# Replace the imports
import sys
sys.modules['ed25519'] = MockEd25519()

# Now import near_api to apply the patch
from near_api import signer, transactions

# Patch the KeyPair class to use PyNaCl
class PatchedKeyPair:
    def __init__(self, secret_key):
        secret_key = secret_key.split(':')[1] if ':' in secret_key else secret_key
        decoded_key = base58.b58decode(secret_key)
        self._signing_key = nacl.signing.SigningKey(decoded_key)
        self._verify_key = self._signing_key.verify_key

    @property
    def public_key(self):
        return self._verify_key.encode()

    def encoded_public_key(self):
        return base58.b58encode(self.public_key).decode('utf-8')

    def sign(self, message):
        signed = self._signing_key.sign(message)
        return signed.signature

# Replace the original KeyPair class
signer.KeyPair = PatchedKeyPair

print("ed25519 patch applied successfully using PyNaCl")