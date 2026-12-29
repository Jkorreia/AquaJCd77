#!/usr/bin/env python3
# AquaJC GNOME 2026-12-28 — correção persistência do papel de parede.
# Bug: aqua-theme.sh (autostart a cada login) fazia gsettings set
# picture-uri/picture-uri-dark/screensaver para aqua-natal-desktop.jpg,
# sobrescrevendo a escolha do utilizador a cada reboot/login.
# Correção: remover só as escritas de wallpaper do autostart. O default
# inicial continua no system-db dconf local.d/02-aqua-interface
# (picture-uri/dark/screensaver = Natal, sem locks), por isso utilizador
# novo vê Natal e a escolha do utilizador (user-db) sobrevive ao login.
# Mantém resto do tema, Flathub, yay/AUR Octopi, login simples,
# wallpapers, Ollama -30%, pt-PT (build 2026-12-27).
import os
os.umask(0o022)
ISO = os.environ.get("AQUA_ISO_WORK", ".")  # pasta de trabalho local (nao incluida)
R = f"{ISO}/rootfs-gnome-final"
def p(rel): return os.path.join(R, rel)

theme = open(p("usr/local/bin/aqua-theme.sh")).read()
old = """# --- papel de parede ---
g org.gnome.desktop.background picture-uri 'file:///usr/share/backgrounds/aqua/aqua-natal-desktop.jpg'
g org.gnome.desktop.background picture-uri-dark 'file:///usr/share/backgrounds/aqua/aqua-natal-desktop.jpg'
g org.gnome.desktop.background picture-options 'zoom'
g org.gnome.desktop.background primary-color '#0b1220'
g org.gnome.desktop.screensaver picture-uri 'file:///usr/share/backgrounds/aqua/aqua-natal-desktop.jpg'
g org.gnome.desktop.screensaver lock-enabled false
"""
new = """# --- papel de parede ---
# NÃO escrever picture-uri/picture-uri-dark/picture-options/primary-color
# nem screensaver picture-uri aqui: este script corre a cada login e
# sobrescreveria a escolha do utilizador (bug corrigido 2026-12-28).
# O default inicial (Natal) vem do system-db dconf
# /etc/dconf/db/local.d/02-aqua-interface, sem locks; a escolha do
# utilizador fica no user-db e sobrevive a reboot/login.
g org.gnome.desktop.screensaver lock-enabled false
"""
assert old in theme or new in theme
if old in theme:
    open(p("usr/local/bin/aqua-theme.sh"), "w").write(theme.replace(old, new))
    print("aqua-theme.sh wallpaper writes removed")
os.chmod(p("usr/local/bin/aqua-theme.sh"), 0o755)

# versão da imagem = data da correção
osrel = open(p("etc/os-release")).read()
osrel = osrel.replace("IMAGE_VERSION=2026.12.27", "IMAGE_VERSION=2026.12.28")
open(p("etc/os-release"), "w").write(osrel)
assert "IMAGE_VERSION=2026.12.28" in open(p("etc/os-release")).read()
assert 'PRETTY_NAME="AquaJC GNOME (base Arch)"' in osrel

# --- auditoria: nenhum outro reset de wallpaper ---
import subprocess
out = subprocess.check_output(
    ["grep", "-RInE", "picture-uri|org.gnome.desktop.background",
     p("usr/local/bin"), p("etc/xdg/autostart"), p("etc/dconf")],
    text=True)
print(out)
for line in out.splitlines():
    if "aqua-theme.sh" in line:
        assert ":#" in line, line  # só comentários, sem escritas
# default inicial presente, sem locks
iface = open(p("etc/dconf/db/local.d/02-aqua-interface")).read()
assert iface.count("aqua-natal-desktop.jpg") == 3
assert not os.path.exists(p("etc/dconf/db/local.d/locks"))
firstboot = open(p("usr/local/bin/aqua-firstboot.sh")).read()
cleanup = open(p("usr/local/bin/aqua-installer-cleanup")).read()
assert "picture" not in firstboot and "picture" not in cleanup
assert "gsettings" not in firstboot and "gsettings" not in cleanup

# --- âmbito mantido 2026-12-27 ---
assert os.path.exists(p("usr/bin/yay")) and os.path.exists(p("usr/bin/flatpak"))
assert os.path.exists(p("usr/lib/gnome-software/plugins-23/libgs_plugin_flatpak.so"))
assert "Aur_Tool_Name=yay" in open(p("etc/skel/.config/octopi/octopi.conf")).read()
assert "Aur_Tool_Name=yay" in open(p("home/aqua/.config/octopi/octopi.conf")).read()
cfg = open(p("var/lib/flatpak/repo/config")).read()
assert 'remote "flathub"' in cfg and "dl.flathub.org" in cfg
oll = open(p("usr/local/bin/aqua-ollama-primeiro-arranque")).read()
assert "set_default_size(616, 560)" in oll and "set_default_size(532, 448)" in oll
assert "login-aquajc-simples.jpg" in open(p("etc/dconf/db/gdm.d/00-background")).read()
assert os.path.exists(p("usr/share/backgrounds/aqua/wallpaper-aqua-forte-2026-12-27-1.jpg"))
assert "pt_PT" in open(p("etc/locale.conf")).read()
fav = open(p("etc/dconf/db/local.d/01-shell-favorites")).read()
assert "org.gnome.Software.desktop" in fav and "octopi.desktop" in fav
subprocess.check_call(["bash", "-n", p("usr/local/bin/aqua-theme.sh")])
print("EDIT AQUAJC GNOME 20261228 OK")
