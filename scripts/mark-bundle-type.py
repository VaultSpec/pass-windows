#!/usr/bin/env python3
"""Writes the installer type into a copy of the app, as Tauri's bundler would, so it can be signed before packaging.

    python3 scripts/mark-bundle-type.py <vaultspec-pass.exe> <out.exe> nsis|msi

The updater reads this mark to know which installer to download. The release workflow signs the marked copies and
then packages them with `tauri bundle --no-binary-patching`, which leaves the signed file untouched.
"""
import sys
from pathlib import Path

UNKNOWN = b"__TAURI_BUNDLE_TYPE_VAR_UNK"
TYPES = {"nsis": b"__TAURI_BUNDLE_TYPE_VAR_NSS", "msi": b"__TAURI_BUNDLE_TYPE_VAR_MSI"}

source, out, kind = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
data = bytearray(source.read_bytes())
at = data.find(UNKNOWN)
if at < 0 or data.find(UNKNOWN, at + 1) >= 0:
    sys.exit(f"expected exactly one bundle type mark in {source}")
data[at:at + len(UNKNOWN)] = TYPES[kind]
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(bytes(data))
print(f"{out}: {kind}")
