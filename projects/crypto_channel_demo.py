"""In-memory signed-message tamper demo; no sockets or interception."""
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ed25519


def demonstrate():
    private = ed25519.Ed25519PrivateKey.generate()
    public = private.public_key()
    message = b'authorized lab message'
    signature = private.sign(message)
    public.verify(signature, message)
    print('Original message: signature valid')
    altered = b'altered lab message'
    try: public.verify(signature, altered)
    except Exception as exc:
        if exc.__class__.__name__ != 'InvalidSignature': raise
        print('Modified message: signature rejected')

if __name__ == '__main__': demonstrate()
