# Preservation Report — 0.8.0 Audit Workspace

The uploaded 0.7.0 archive was opened read-only. Its SHA-256 is `35a3aa461a52d4d6adcae7ea99c9df6d1426d4b75851a0b0e6998c7a64bbb31f`. The archive is a stored ZIP; its embedded source archives were not recursively ingested.

The output package is constructed by copying the extracted 0.7.0 tree and adding only the paths listed in `audit/CHANGE-MANIFEST-0.8.0.json`. The verifier `scripts/audit/verify_preservation.py` compares every original ZIP member's uncompressed bytes and allows only new members. The final recorded result is generated after packaging, not asserted in advance.
