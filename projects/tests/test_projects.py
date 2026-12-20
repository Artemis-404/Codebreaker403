import hashlib
import tempfile
import unittest
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric import ed25519, rsa
from cryptography.hazmat.primitives import serialization
from projects import crypto_channel_demo, endpoint_detection, file_triage, iot_simulator, packet_game, wireless_audit
from projects.rsa_tool import decrypt, encrypt

class ProjectTests(unittest.TestCase):
    def test_rsa_round_trip_short_and_hybrid(self):
        private = rsa.generate_private_key(public_exponent=65537, key_size=3072)
        priv = private.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
        pub = private.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
        for payload in (b'hello', b'x' * 4096):
            self.assertEqual(decrypt(encrypt(payload, pub), priv), payload)

    def test_rsa_rejects_modified_ciphertext(self):
        private = rsa.generate_private_key(public_exponent=65537, key_size=3072)
        priv = private.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
        pub = private.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
        blob = bytearray(encrypt(b'test', pub)); blob[-1] ^= 1
        with self.assertRaises(Exception): decrypt(bytes(blob), priv)

    def test_file_triage_sha256(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'sample.txt'; p.write_bytes(b'abc')
            self.assertEqual(file_triage.inspect(p)['sha256'], hashlib.sha256(b'abc').hexdigest())

    def test_packet_game(self):
        self.assertEqual(packet_game.play(), len(packet_game.SAMPLES))

    def test_iot_state_and_access(self):
        house = iot_simulator.House({'CARD'})
        self.assertTrue(house.scan_card('CARD')); self.assertFalse(house.status()['door_locked'])
        self.assertFalse(house.scan_card('NOPE')); self.assertTrue(house.status()['door_locked'])

    def test_wireless_audit(self):
        self.assertTrue(wireless_audit.audit({'encryption':'OPEN','wps_enabled':True,'password_length':4}))
        self.assertEqual(wireless_audit.audit({'encryption':'WPA3','wps_enabled':False,'password_length':20}), [])

    def test_endpoint_detection(self):
        findings = endpoint_detection.detect([{'type':'keyboard_hook_install'}])
        self.assertEqual(len(findings), 1)

    def test_signature_rejects_tampering(self):
        private = ed25519.Ed25519PrivateKey.generate(); public = private.public_key()
        signature = private.sign(b'original')
        with self.assertRaises(Exception): public.verify(signature, b'changed')

if __name__ == '__main__': unittest.main()
