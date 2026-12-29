#!/usr/bin/env python3
import sys, os, json, hashlib, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def main():
    if len(sys.argv) < 3: sys.exit('usage: make_pack.py <pack.zip> <version> [min_shell]')
    src, version = sys.argv[1], int(sys.argv[2])
    min_shell = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    plain = open(src, 'rb').read()
    key = os.urandom(32); nonce = os.urandom(12)
    blob = nonce + AESGCM(key).encrypt(nonce, plain, None)
    os.makedirs('launcher/pack', exist_ok=True)
    open('launcher/pack/file', 'wb').write(blob)
    info = {'version': version, 'min_shell': min_shell, 'size': len(blob), 'sha256': hashlib.sha256(blob).hexdigest(), 'key': base64.b64encode(key).decode(), 'sig': 'AAAA'}
    open('launcher/pack', 'w').write(json.dumps(info))
    print('wrote launcher/pack/file', len(blob), 'bytes; version', version)

if __name__ == '__main__': main()
