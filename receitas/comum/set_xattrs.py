#!/usr/bin/env python3
"""Reaplica os xattrs reais do ISO original (security.capability) nos
ficheiros extraídos. Corre DENTRO da mesma sessão fakeroot que o mksquashfs,
para os xattrs ficarem registados na base de dados do fakeroot e serem
lidos pelo mksquashfs. Os xattrs user.hatch_tainted são do ambiente e
não pertencem ao ISO: são ignorados."""
import json, base64, os, sys

ROOT = "./rootfs/squashfs-root"
with open("./xattrs.json") as f:
    data = json.load(f)

n = 0
for rel, attrs in data.items():
    real = {k: v for k, v in attrs.items() if not k.startswith("user.hatch_tainted")}
    if not real:
        continue
    path = os.path.join(ROOT, rel)
    for name, b64 in real.items():
        os.setxattr(path, name, base64.b64decode(b64), follow_symlinks=False)
        n += 1
        print(f"set {name} on {rel}")
print(f"applied {n} xattrs")
sys.exit(0 if n == 5 else 1)
