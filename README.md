# AI Launcher Updates (GitHub)

Updates for the patched AI Launcher build are served from this repo:
https://raw.githubusercontent.com/morafbi/ai-launcher-updates/main

- launcher/satellites : satellites list JSON {"satellites":[{"id":"19.2E","name":"Astra 19.2E"}]}
- launcher/pack       : pack info JSON (version, min_shell, size, sha256, key, sig)
- launcher/pack/file  : encrypted launcher screen pack (nonce||AES-256-GCM)

Generate pack files with make_pack.py from a decrypted pack ZIP:
  python3 make_pack.py <pack.zip> <version>
then upload launcher/pack and launcher/pack/file here.
Public repo: the pack key in launcher/pack is visible to anyone.
