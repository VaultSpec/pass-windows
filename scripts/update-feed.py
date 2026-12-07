#!/usr/bin/env python3
"""Writes latest.json, the updater feed, for the installers in a folder (each with its .sig from `tauri signer sign`).

    python3 scripts/update-feed.py <folder> <version> <download base URL>
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

folder, version, base = Path(sys.argv[1]), sys.argv[2], sys.argv[3].rstrip("/")
platforms = {}
for arch, target in (("x64", "x86_64"), ("arm64", "aarch64")):
    for kind, pattern in (("nsis", f"*_{arch}-setup.exe"), ("msi", f"*_{arch}*.msi")):
        found = sorted(folder.glob(pattern))
        if not found:
            continue
        file = found[0]
        entry = {"signature": (folder / (file.name + ".sig")).read_text().strip(), "url": f"{base}/{file.name}"}
        platforms[f"windows-{target}-{kind}"] = entry
        # The plain key is for updaters that don't know their installer type: the setup .exe.
        if kind == "nsis":
            platforms[f"windows-{target}"] = entry
if "windows-x86_64" not in platforms:
    sys.exit("no x64 setup .exe found")
feed = {"version": version, "notes": f"VaultSpec Pass for Windows {version}",
        "pub_date": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "platforms": platforms}
(folder / "latest.json").write_text(json.dumps(feed, indent=2) + "\n")
print(json.dumps(feed, indent=2))
