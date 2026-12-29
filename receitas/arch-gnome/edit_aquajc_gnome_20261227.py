#!/usr/bin/env python3
# AquaJC GNOME 2026-12-27 (build do José; AquaJCd77 comum NÃO usado)
# Mantém correções GNOME 2026-12-26 (Natal desktop, DNS Google, lhama
# Ollama, chooser 616x560/conversa 532x448 -30%, pt-PT, qBittorrent).
# Novo: nome AquaJC GNOME, ícone icone-aquajc-2026-12-27, login simples
# (regra login-aquajc-simples: AquaJC topo, archlinux base baixo, centro
# livre p/ GDM), 12 wallpapers 2026-12-27, Flathub sempre ligado
# (seed system+user, plugin GNOME Software já presente), AUR/yay Octopi.
import os, shutil, subprocess
os.umask(0o022)
ISO = os.environ.get("AQUA_ISO_WORK", ".")  # pasta de trabalho local (nao incluida)
R = f"{ISO}/rootfs-gnome-final"
W = f"{ISO}/gnome-20261227-work"
def p(rel): return os.path.join(R, rel)
def write(rel, data, mode=0o644):
    fp = p(rel); os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "wb") as f: f.write(data if isinstance(data, bytes) else data.encode())
    os.chmod(fp, mode); print("write", rel)
def sub(rel, pairs, required=False):
    fp = p(rel)
    if not os.path.exists(fp):
        print("skip missing", rel); return
    s = open(fp, encoding="utf-8", errors="ignore").read(); orig = s
    for a, b in pairs:
        if required: assert a in s or b in s, (rel, a)
        s = s.replace(a, b)
    if s != orig:
        open(fp, "w", encoding="utf-8").write(s); print("sub", rel)

from PIL import Image, ImageFilter, ImageDraw, ImageFont

# --- Nome AquaJC GNOME ---
sub("etc/os-release", [
    ('NAME="Aqua Linux"', 'NAME="AquaJC GNOME"'),
    ('PRETTY_NAME="Aqua Linux (base Arch)"', 'PRETTY_NAME="AquaJC GNOME (base Arch)"'),
    ("IMAGE_VERSION=2026.12.03", "IMAGE_VERSION=2026.12.27"),
], required=True)
for rel in ["usr/share/applications/aqua-installer.desktop",
            "etc/skel/Desktop/aqua-installer.desktop",
            "home/aqua/Desktop/aqua-installer.desktop"]:
    sub(rel, [("Instalar o Aqua Linux", "Instalar o AquaJC GNOME")])
sub("etc/calamares/branding/aqua/branding.desc", [
    ("productName:         Aqua Linux", "productName:         AquaJC GNOME"),
    ("shortProductName:    Aqua", "shortProductName:    AquaJC"),
    ("versionedName:       Aqua Linux 2026.12", "versionedName:       AquaJC GNOME 2026.12"),
    ("shortVersionedName:  Aqua 2026.12", "shortVersionedName:  AquaJC 2026.12"),
    ("bootloaderEntryName: Aqua Linux", "bootloaderEntryName: AquaJC GNOME"),
], required=True)
sub("etc/calamares/branding/aqua/show.qml", [("Aqua Linux", "AquaJC GNOME")])
for rel in ["usr/local/bin/aqua-welcome", "usr/local/bin/aqua-info",
            "usr/local/bin/aqua-ollama-primeiro-arranque"]:
    sub(rel, [("Aqua Linux", "AquaJC GNOME")])
# títulos boot BIOS/UEFI
for fn in os.listdir(f"{W}/isoextract"):
    fp = f"{W}/isoextract/{fn}"
    s = open(fp).read()
    s = s.replace("Aqua Linux  -  Arch based", "AquaJC GNOME  -  Arch/GNOME")
    s = s.replace("Aqua Linux", "AquaJC GNOME")
    open(fp, "w").write(s); print("boot title", fn)

# --- Ícone AquaJC aprovado ---
icon = Image.open(f"{ISO}/icone-aquajc-2026-12-27.webp").convert("RGB")
for size in (32, 48, 64, 128, 256, 512):
    fp = p(f"usr/share/icons/hicolor/{size}x{size}/apps/aqua-logo.png")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    icon.resize((size, size), Image.LANCZOS).save(fp, "PNG"); os.chmod(fp, 0o644)
for rel in ["usr/share/pixmaps/aqua-logo.png",
            "etc/calamares/branding/aqua/aqua-logo.png"]:
    icon.resize((512, 512), Image.LANCZOS).save(p(rel), "PNG"); os.chmod(p(rel), 0o644)
print("icon aquajc ok")

# --- Login simples: fundo azul derivado da regra, sem UI cozida ---
# AquaJC (ícone+nome) no topo, símbolo Arch original + archlinux em
# baixo, centro livre para o GDM desenhar utilizador/palavra-passe.
login_src = Image.open(f"{ISO}/login-aquajc-simples-regra-2026-12-27.webp").convert("RGB")
Wpx, Hpx = 1920, 1080
bg = Image.new("RGB", (Wpx, Hpx))
top = (3, 24, 58); mid = (4, 52, 110); bot = (7, 82, 150)
px = bg.load()
for y in range(Hpx):
    t = y / Hpx
    c = tuple(int(top[i] + (mid[i]-top[i]) * (t*2)) if t < 0.5
              else int(mid[i] + (bot[i]-mid[i]) * ((t-0.5)*2)) for i in range(3))
    for x in range(0, Wpx, 8):
        for dx in range(8): px[x+dx, y] = c
wave = Image.new("RGB", (Wpx, Hpx), (0, 0, 0)); d = ImageDraw.Draw(wave)
d.ellipse([-Wpx*0.35, Hpx*0.55, Wpx*0.75, Hpx*1.45], fill=(18, 90, 160))
d.ellipse([Wpx*0.35, Hpx*0.72, Wpx*1.45, Hpx*1.6], fill=(10, 64, 128))
d.ellipse([-Wpx*0.2, -Hpx*0.55, Wpx*0.45, Hpx*0.25], fill=(8, 44, 96))
wave = wave.filter(ImageFilter.GaussianBlur(90))
bg = Image.blend(bg, Image.blend(bg, wave, 0.55), 0.85)
draw = ImageDraw.Draw(bg)
bold = p("usr/share/fonts/TTF/DejaVuSans-Bold.ttf")
# ícone AquaJC com cantos arredondados, topo centro
ic = icon.resize((150, 150), Image.LANCZOS)
mask = Image.new("L", (150, 150), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, 149, 149], radius=28, fill=255)
bg.paste(ic, ((Wpx-150)//2, 52), mask)
font_title = ImageFont.truetype(bold, 58)
txt = "AquaJC GNOME"
bb = draw.textbbox((0, 0), txt, font=font_title)
draw.text(((Wpx-(bb[2]-bb[0]))//2-bb[0], 218), txt, font=font_title, fill=(255, 255, 255))
# archlinux base em baixo (símbolo original do rootfs)
sym = Image.open(p("usr/share/pixmaps/archlinux-logo.png")).convert("RGBA")
sym = sym.resize((72, 72), Image.LANCZOS)
font_arch = ImageFont.truetype(bold, 48)
atxt = "archlinux"
ab = draw.textbbox((0, 0), atxt, font=font_arch)
total = sym.width + 16 + (ab[2]-ab[0])
x0 = (Wpx-total)//2; y0 = Hpx - 44 - 72
bg.paste(sym, (x0, y0), sym)
draw.text((x0+sym.width+16-ab[0], y0+(72-(ab[3]-ab[1]))//2-ab[1]), atxt,
          font=font_arch, fill=(255, 255, 255))
bg.save(p("usr/share/backgrounds/aqua/login-aquajc-simples.jpg"), "JPEG", quality=92)
os.chmod(p("usr/share/backgrounds/aqua/login-aquajc-simples.jpg"), 0o644)
bg.save(f"{W}/login-aquajc-gnome-preview.jpg", "JPEG", quality=92)
# GDM usa o login simples (desktop mantém Natal)
write("etc/dconf/db/gdm.d/00-background",
      "[org/gnome/desktop/background]\n"
      "picture-uri='file:///usr/share/backgrounds/aqua/login-aquajc-simples.jpg'\n"
      "picture-uri-dark='file:///usr/share/backgrounds/aqua/login-aquajc-simples.jpg'\n"
      "picture-options='zoom'\n")
print("login simples ok")

# --- 12 wallpapers novos no sistema + coleção GNOME ---
names = [(f"wallpaper-aqua-2026-12-27-{i}", f"AquaJC 2026-12-27 {i}") for i in range(1, 5)] + \
        [(f"wallpaper-aqua-forte-2026-12-27-{i}", f"AquaJC Forte 2026-12-27 {i}") for i in range(1, 9)]
xml = open(p("usr/share/gnome-background-properties/aqua.xml")).read()
entries = ""
for base, label in names:
    im = Image.open(f"{ISO}/aqua-suse-assets/{base}.webp").convert("RGB")
    im.save(p(f"usr/share/backgrounds/aqua/{base}.jpg"), "JPEG", quality=90)
    os.chmod(p(f"usr/share/backgrounds/aqua/{base}.jpg"), 0o644)
    if base not in xml:
        entries += f"""  <wallpaper deleted="false">
    <name>{label}</name>
    <filename>/usr/share/backgrounds/aqua/{base}.jpg</filename>
    <options>zoom</options>
    <shade_type>solid</shade_type>
    <pcolor>#0d3b4c</pcolor>
    <scolor>#0d3b4c</scolor>
  </wallpaper>
"""
if "login-aquajc-simples" not in xml:
    entries += """  <wallpaper deleted="false">
    <name>AquaJC Início de Sessão Simples</name>
    <filename>/usr/share/backgrounds/aqua/login-aquajc-simples.jpg</filename>
    <options>zoom</options>
    <shade_type>solid</shade_type>
    <pcolor>#0d3b4c</pcolor>
    <scolor>#0d3b4c</scolor>
  </wallpaper>
"""
if entries:
    write("usr/share/gnome-background-properties/aqua.xml",
          xml.replace("</wallpapers>", entries + "</wallpapers>"))
print("wallpapers 12 ok")

# --- AUR/yay Octopi (reversão José 2026-12-27) ---
for rel in ["etc/skel/.config/octopi/octopi.conf", "home/aqua/.config/octopi/octopi.conf"]:
    write(rel, "[General]\nAur_Tool_Name=yay\n")
assert os.path.exists(p("usr/bin/yay"))

# --- Flathub sempre ligado: seed system + user (skel/home hardlinks) ---
src_fp = f"{ISO}/suse-tw-work/rootfs/var/lib/flatpak"
dst_fp = p("var/lib/flatpak")
if os.path.exists(dst_fp): shutil.rmtree(dst_fp)
shutil.copytree(src_fp, dst_fp, symlinks=True)
for root, dirs, files in os.walk(dst_fp):
    os.chmod(root, 0o755)
    for f in files:
        fp = os.path.join(root, f)
        if not os.path.islink(fp): os.chmod(fp, 0o644)
cfgp = os.path.join(dst_fp, "repo/config")
cfg = open(cfgp).read().replace("mode=bare-user-only", "mode=bare")
open(cfgp, "w").write(cfg); os.chmod(cfgp, 0o644)
assert 'remote "flathub"' in cfg and "dl.flathub.org" in cfg
for base in ["etc/skel/.local/share/flatpak", "home/aqua/.local/share/flatpak"]:
    dst = p(base)
    if os.path.exists(dst): shutil.rmtree(dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.check_call(["cp", "-al", dst_fp, dst])
    uc = os.path.join(dst, "repo/config")
    os.unlink(uc)
    open(uc, "w").write(cfg.replace("mode=bare\n", "mode=bare-user-only\n"))
    os.chmod(uc, 0o644)
    print("flathub user seed", base)
print("flathub seed ok")

# --- verificações de âmbito (manter 2026-12-26) ---
assert os.path.exists(p("usr/lib/gnome-software/plugins-23/libgs_plugin_flatpak.so"))
assert os.path.exists(p("usr/bin/flatpak")) and os.path.exists(p("usr/bin/gnome-software"))
assert os.path.exists(p("usr/bin/qbittorrent")) and os.path.exists(p("usr/bin/ollama"))
oll = open(p("usr/local/bin/aqua-ollama-primeiro-arranque")).read()
assert "set_default_size(616, 560)" in oll and "set_default_size(532, 448)" in oll
subprocess.check_call(["python3", "-m", "py_compile", p("usr/local/bin/aqua-ollama-primeiro-arranque")])
assert "aqua-natal-desktop.jpg" in open(p("etc/dconf/db/local.d/02-aqua-interface")).read()
assert "8.8.8.8" in open(p("etc/NetworkManager/conf.d/10-aqua-dns-google.conf")).read()
fav = open(p("etc/dconf/db/local.d/01-shell-favorites")).read()
assert "org.gnome.Software.desktop" in fav and "octopi.desktop" in fav
assert "muse" not in [l for l in fav.splitlines() if l.startswith("favorite-apps")][0].lower()
assert "pt_PT" in open(p("etc/locale.conf")).read()
# dconf gdm recompilado com o dconf do rootfs
subprocess.check_call([p("usr/bin/dconf"), "compile",
                       p("etc/dconf/db/gdm"), p("etc/dconf/db/gdm.d")])
os.chmod(p("etc/dconf/db/gdm"), 0o644)
print("checks ambito OK")
print("EDIT AQUAJC GNOME OK")
