#!/usr/bin/env python3
# Edit31 2026-12-27: AquaJC Plasma (build do José; AquaJCd77 comum NÃO usado)
# - Ollama -30%: chooser 616x560, conversa 532x448 (script final GNOME/SUSE)
# - Flathub sempre ligado: seed system remote+appstream (Discover instalado à parte)
# - AUR/yay no Octopi (reversão José 2026-12-27) confirmado
# - 12 wallpapers novos no sistema (Plasma wallpaper packages + backgrounds)
# - Nome AquaJC Plasma, ícone icone-aquajc-2026-12-27.webp
# - Login simples: fundo azul derivado de login-aquajc-simples-regra, sem UI
#   cozida; SDDM desenha ícone AquaJC + "AquaJC Plasma" topo e archlinux +
#   KDE Plasma em baixo.
import os, json, shutil, subprocess
os.umask(0o022)
ISO = os.environ.get("AQUA_ISO_WORK", ".")  # pasta de trabalho local (nao incluida)
R = f"{ISO}/plasma-work/rootfs"
def p(rel): return os.path.join(R, rel)
def write(rel, data, mode=0o644):
    fp = p(rel); os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "wb") as f: f.write(data if isinstance(data, bytes) else data.encode())
    os.chmod(fp, mode); print("write", rel)
def sub(rel, pairs):
    fp = p(rel); s = open(fp, encoding="utf-8", errors="ignore").read(); orig = s
    for a, b in pairs: s = s.replace(a, b)
    if s != orig:
        open(fp, "w", encoding="utf-8").write(s); print("sub", rel)

from PIL import Image, ImageFilter, ImageDraw

# --- Ollama script (chooser+conversa compactos) ---
src = open(f"{ISO}/suse-tw-work/rootfs/usr/local/bin/aqua-ollama-primeiro-arranque").read()
src = src.replace("AquaJC SUSE", "AquaJC Plasma")
assert "set_default_size(616, 560)" in src and "set_default_size(532, 448)" in src
write("usr/local/bin/aqua-ollama-primeiro-arranque", src, 0o755)
subprocess.check_call(["python3", "-m", "py_compile", p("usr/local/bin/aqua-ollama-primeiro-arranque")])

# --- Nome AquaJC Plasma ---
sub("etc/os-release", [
    ('NAME="Aqua Linux"', 'NAME="AquaJC Plasma"'),
    ('PRETTY_NAME="Aqua Linux (base Arch)"', 'PRETTY_NAME="AquaJC Plasma (base Arch/KDE)"'),
    ("IMAGE_VERSION=2026.12.03", "IMAGE_VERSION=2026.12.27"),
])
for rel in ["usr/share/applications/aqua-installer.desktop",
            "etc/skel/Desktop/aqua-installer.desktop",
            "home/aqua/Desktop/aqua-installer.desktop"]:
    sub(rel, [("Instalar o Aqua Linux", "Instalar o AquaJC Plasma")])
sub("etc/calamares/branding/aqua/branding.desc", [
    ("productName:         Aqua Linux", "productName:         AquaJC Plasma"),
    ("shortProductName:    Aqua", "shortProductName:    AquaJC"),
    ("versionedName:       Aqua Linux 2026.12", "versionedName:       AquaJC Plasma 2026.12"),
    ("shortVersionedName:  Aqua 2026.12", "shortVersionedName:  AquaJC 2026.12"),
    ("bootloaderEntryName: Aqua Linux", "bootloaderEntryName: AquaJC Plasma"),
    ('productLogo:    "aqua-logo.svg"', 'productLogo:    "aqua-logo.png"'),
    ('productIcon:    "aqua-logo.svg"', 'productIcon:    "aqua-logo.png"'),
    ('productWelcome: "aqua-logo.svg"', 'productWelcome: "aqua-logo.png"'),
])
sub("etc/calamares/branding/aqua/show.qml", [("Aqua Linux", "AquaJC Plasma")])

# --- Ícone AquaJC aprovado ---
icon = Image.open(f"{ISO}/icone-aquajc-2026-12-27.webp").convert("RGB")
for size in (32, 48, 64, 128, 256, 512):
    fp = p(f"usr/share/icons/hicolor/{size}x{size}/apps/aqua-logo.png")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    icon.resize((size, size), Image.LANCZOS).save(fp, "PNG"); os.chmod(fp, 0o644)
icon.resize((512, 512), Image.LANCZOS).save(p("usr/share/pixmaps/aqua-logo.png"), "PNG")
os.chmod(p("usr/share/pixmaps/aqua-logo.png"), 0o644)
icon.resize((512, 512), Image.LANCZOS).save(p("etc/calamares/branding/aqua/aqua-logo.png"), "PNG")
os.chmod(p("etc/calamares/branding/aqua/aqua-logo.png"), 0o644)
# SDDM logo (quadrado)
icon.resize((320, 320), Image.LANCZOS).save(p("usr/share/sddm/themes/aqua/logo-aqua.png"), "PNG")
os.chmod(p("usr/share/sddm/themes/aqua/logo-aqua.png"), 0o644)
print("icon aquajc ok")

# --- Login simples: fundo azul sem UI cozida (derivado da regra) ---
login = Image.open(f"{ISO}/login-aquajc-simples-regra-2026-12-27.webp").convert("RGB")
W, H = login.size  # 2048x1152
# gradiente vertical amostrado das cores da imagem + ondas suaves em baixo
bg = Image.new("RGB", (W, H))
top = (3, 24, 58); mid = (4, 52, 110); bot = (7, 82, 150)
px = bg.load()
for y in range(H):
    t = y / H
    c = tuple(int(top[i] + (mid[i]-top[i]) * (t*2)) if t < 0.5
              else int(mid[i] + (bot[i]-mid[i]) * ((t-0.5)*2)) for i in range(3))
    for x in range(0, W, 8):
        for dx in range(8): px[x+dx, y] = c
wave = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(wave)
d.ellipse([-W*0.35, H*0.55, W*0.75, H*1.45], fill=(18, 90, 160))
d.ellipse([W*0.35, H*0.72, W*1.45, H*1.6], fill=(10, 64, 128))
d.ellipse([-W*0.2, -H*0.55, W*0.45, H*0.25], fill=(8, 44, 96))
wave = wave.filter(ImageFilter.GaussianBlur(90))
bg = Image.blend(bg, Image.blend(bg, wave, 0.55), 0.85)
bg.save(p("usr/share/backgrounds/aqua/login-aquajc-simples.jpg"), "JPEG", quality=90)
os.chmod(p("usr/share/backgrounds/aqua/login-aquajc-simples.jpg"), 0o644)
bg.save(f"{ISO}/plasma-work/login-aquajc-plasma-preview.jpg", "JPEG", quality=90)
sub("usr/share/sddm/themes/aqua/theme.conf", [
    ("background=/usr/share/backgrounds/aqua/aqua-suse-03.jpg",
     "background=/usr/share/backgrounds/aqua/login-aquajc-simples.jpg")])
sub("usr/share/sddm/themes/aqua/Main.qml", [
    ('text: "Aqua Plasma"', 'text: "AquaJC Plasma"'),
    ("width: 118; height: 177", "width: 138; height: 138"),
])
sub("usr/share/sddm/themes/aqua/metadata.desktop", [("Name=Aqua\n", "Name=AquaJC Plasma\n")])
print("login simples ok")

# --- 12 wallpapers novos ---
names = [(f"wallpaper-aqua-2026-12-27-{i}", f"Aqua 2026-12-27 {i}") for i in range(1, 5)] + \
        [(f"wallpaper-aqua-forte-2026-12-27-{i}", f"Aqua Forte 2026-12-27 {i}") for i in range(1, 9)]
for idx, (base, label) in enumerate(names):
    im = Image.open(f"{ISO}/aqua-suse-assets/{base}.webp").convert("RGB")
    im.save(p(f"usr/share/backgrounds/aqua/{base}.jpg"), "JPEG", quality=90)
    os.chmod(p(f"usr/share/backgrounds/aqua/{base}.jpg"), 0o644)
    pkg = f"Aqua{25+idx:02d}"
    dpath = p(f"usr/share/wallpapers/{pkg}/contents/images")
    os.makedirs(dpath, exist_ok=True)
    im.save(os.path.join(dpath, "2048x1152.jpg"), "JPEG", quality=90)
    os.chmod(os.path.join(dpath, "2048x1152.jpg"), 0o644)
    meta = {"KPackageStructure": "Plasma/Wallpaper",
            "KPlugin": {"Authors": [{"Name": "AquaJC"}], "Id": pkg,
                        "License": "CC-BY-SA-4.0", "Name": label}}
    write(f"usr/share/wallpapers/{pkg}/metadata.json", json.dumps(meta, indent=4) + "\n")
print("wallpapers 12 ok Aqua25-Aqua36")

# --- Octopi AUR/yay (reversão) + Discover na dock/favoritos ---
for rel in ["etc/skel/.config/octopi/octopi.conf", "home/aqua/.config/octopi/octopi.conf"]:
    write(rel, "[General]\nAur_Tool_Name=yay\n")
for base in ["etc/skel", "home/aqua"]:
    write(f"{base}/.config/plank/dock1/launchers/org.kde.discover.dockitem",
          "[PlankDockItemPreferences]\nLauncher=file:///usr/share/applications/org.kde.discover.desktop\n")
    sub(f"{base}/.config/plank/dock1/settings",
        [("octopi.dockitem;;", "octopi.dockitem;;org.kde.discover.dockitem;;")])
for rel in ["usr/share/plasma/look-and-feel/org.kde.breezedark.desktop/contents/layouts/org.kde.plasma.desktop-layout.js",
            "usr/share/plasma/look-and-feel/org.kde.aqua.desktop/contents/layouts/org.kde.plasma.desktop-layout.js"]:
    if os.path.exists(p(rel)):
        sub(rel, [('"octopi.desktop",', '"octopi.desktop", "org.kde.discover.desktop",'),
                  ("Aqua Linux —", "AquaJC Plasma —")])
print("octopi yay + discover dock ok")

# --- Flathub system seed (remote ligado + appstream, igual SUSE) ---
src_fp = f"{ISO}/suse-tw-work/rootfs/var/lib/flatpak"
dst_fp = p("var/lib/flatpak")
if os.path.exists(dst_fp): shutil.rmtree(dst_fp)
shutil.copytree(src_fp, dst_fp, symlinks=True)
for root, dirs, files in os.walk(dst_fp):
    os.chmod(root, 0o755)
    for f in files:
        fp = os.path.join(root, f)
        if not os.path.islink(fp): os.chmod(fp, 0o644)
cfg = open(os.path.join(dst_fp, "repo/config")).read()
assert 'remote "flathub"' in cfg and "dl.flathub.org" in cfg
print("flathub seed ok", cfg.count("flathub"))

# permissões árvores criadas legíveis
for rel in ["usr/share/wallpapers", "usr/share/backgrounds/aqua"]:
    for root, dirs, files in os.walk(p(rel)):
        os.chmod(root, 0o755)
        for f in files: os.chmod(os.path.join(root, f), 0o644)
print("EDIT31 OK")
