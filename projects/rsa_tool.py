"""Small-file RSA-OAEP and hybrid file encryption utility."""
from __future__ import annotations
import argparse
from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

MAGIC = b"CB403RSA1"


def generate_keys(private_path: Path, public_path: Path, passphrase: str | None = None) -> None:
    key = rsa.generate_private_key(public_exponent=65537, key_size=3072)
    encryption = (serialization.BestAvailableEncryption(passphrase.encode()) if passphrase
                  else serialization.NoEncryption())
    private_path.write_bytes(key.private_bytes(serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8, encryption))
    try:
        private_path.chmod(0o600)
    except OSError:
        pass  # File permission semantics vary by platform.
    public_path.write_bytes(key.public_key().public_bytes(serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo))


def encrypt(data: bytes, public_pem: bytes) -> bytes:
    pub = serialization.load_pem_public_key(public_pem)
    if len(data) <= 318:  # OAEP/SHA-256 capacity for a 3072-bit RSA key
        return b"R" + pub.encrypt(data, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(), label=None))
    key = AESGCM.generate_key(bit_length=256)
    nonce = __import__('os').urandom(12)
    wrapped = pub.encrypt(key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
        algorithm=hashes.SHA256(), label=None))
    return MAGIC + len(wrapped).to_bytes(2, 'big') + wrapped + nonce + AESGCM(key).encrypt(nonce, data, MAGIC)


def decrypt(blob: bytes, private_pem: bytes, passphrase: str | None = None) -> bytes:
    key = serialization.load_pem_private_key(private_pem, password=passphrase.encode() if passphrase else None)
    if blob.startswith(MAGIC):
        n = int.from_bytes(blob[len(MAGIC):len(MAGIC)+2], 'big')
        start = len(MAGIC) + 2
        wrapped, nonce, ciphertext = blob[start:start+n], blob[start+n:start+n+12], blob[start+n+12:]
        aes_key = key.decrypt(wrapped, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(), label=None))
        return AESGCM(aes_key).decrypt(nonce, ciphertext, MAGIC)
    if blob[:1] != b"R":
        raise ValueError("Unrecognized ciphertext format")
    return key.decrypt(blob[1:], padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
        algorithm=hashes.SHA256(), label=None))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='cmd', required=True)
    g = sub.add_parser('keygen'); g.add_argument('--private', default='private.pem'); g.add_argument('--public', default='public.pem'); g.add_argument('--passphrase')
    e = sub.add_parser('encrypt'); e.add_argument('input'); e.add_argument('output'); e.add_argument('--public', default='public.pem')
    d = sub.add_parser('decrypt'); d.add_argument('input'); d.add_argument('output'); d.add_argument('--private', default='private.pem'); d.add_argument('--passphrase')
    a = p.parse_args()
    if a.cmd == 'keygen': generate_keys(Path(a.private), Path(a.public), a.passphrase)
    elif a.cmd == 'encrypt': Path(a.output).write_bytes(encrypt(Path(a.input).read_bytes(), Path(a.public).read_bytes()))
    else: Path(a.output).write_bytes(decrypt(Path(a.input).read_bytes(), Path(a.private).read_bytes(), a.passphrase))
    print(f"{a.cmd} complete")

if __name__ == '__main__': main()
