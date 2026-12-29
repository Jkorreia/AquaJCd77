import os, stat
R="./plasma-work/rootfs"
def write(path, content, mode=None):
    st=os.stat(path) if os.path.exists(path) else None
    with open(path,"w") as f: f.write(content)
    os.chmod(path, mode if mode is not None else (stat.S_IMODE(st.st_mode) if st else 0o644))
    print(path, oct(os.stat(path).st_mode))

wallpaper='''#!/bin/sh
# AquaJC Plasma — wallpaper predefinido SO na primeira sessao.
# Nunca sobrescreve a escolha do utilizador: marcador em ~/.config/aqua/
# e, mesmo sem marcador, se ja houver uma imagem escolhida na config do
# Plasma (diferente da predefinida/stock), nao toca em nada.
MARKER="$HOME/.config/aqua/wallpaper-predefinido-aplicado"
[ -e "$MARKER" ] && exit 0
mkdir -p "$HOME/.config/aqua" 2>/dev/null
APPLETS="$HOME/.config/plasma-org.kde.plasma.desktop-appletsrc"
user_choice() {
  [ -f "$APPLETS" ] || return 1
  # Image= com valor que nao seja a predefinida Aqua nem stock KDE
  grep -E '^Image=' "$APPLETS" 2>/dev/null | grep -vE 'wallpaper-sistema-plasma|Image=(Next|Default)?[[:space:]]*$|/usr/share/wallpapers/' | grep -q .
}
if user_choice; then : > "$MARKER"; exit 0; fi
export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR:-/run/user/$(id -u)}
# Esperar o plasmashell responder (sem sleep fixo; max ~60s, passo 0.5s)
i=0
while [ $i -lt 120 ]; do
  if qdbus6 org.kde.plasmashell /PlasmaShell org.freedesktop.DBus.Peer.Ping >/dev/null 2>&1; then
    break
  fi
  i=$((i+1)); sleep 0.5
done
# Re-verificar mesmo antes de aplicar (utilizador pode ter mudado entretanto)
if user_choice; then : > "$MARKER"; exit 0; fi
if qdbus6 org.kde.plasmashell /PlasmaShell evaluateScript 'desktops().forEach(d=>{d.wallpaperPlugin="org.kde.image";d.currentConfigGroup=["Wallpaper","org.kde.image","General"];d.writeConfig("Image","file:///usr/share/backgrounds/aqua/wallpaper-sistema-plasma.jpg");d.reloadConfig()})' >/dev/null 2>&1; then
  : > "$MARKER"
fi
exit 0
'''
write(f"{R}/usr/local/bin/aqua-plasma-wallpaper", wallpaper, 0o755)

write(f"{R}/etc/xdg/autostart/aqua-plasma-wallpaper.desktop", '''[Desktop Entry]
Type=Application
Name=Aqua Plasma Wallpaper
Exec=/usr/local/bin/aqua-plasma-wallpaper
X-KDE-autostart-phase=1
OnlyShowIn=KDE;
NoDisplay=true
''', 0o644)

# Plank: sem sleep 20, sem esperar pelo painel; fase 1 (logo apos fase 0)
write(f"{R}/etc/xdg/autostart/aqua-plank.desktop", '''[Desktop Entry]
Type=Application
Name=Dock Aqua (Plank)
Name[pt]=Dock Aqua (Plank)
Comment=Dock de vidro com zoom
Exec=/usr/local/bin/aqua-plank
Icon=plank
Terminal=false
OnlyShowIn=KDE;
X-KDE-autostart-phase=1
StartupNotify=false
''', 0o644)

# Wrapper Plank: polling XWayland 0.2s em vez de 2s
write(f"{R}/usr/local/bin/aqua-plank", '''#!/bin/sh
# AquaJC Plasma — Plank (dock vidro zoom) na sessao Plasma Wayland via
# XWayland. Arranca logo que o socket XWayland existe (sem atrasos
# artificiais) e reinicia se cair (PC antigo/QEMU).
export XDG_SESSION_TYPE=x11
export GDK_BACKEND=x11
i=0
while [ $i -lt 900 ]; do
  ls /tmp/.X11-unix/X* >/dev/null 2>&1 && break
  i=$((i+1)); sleep 0.2
done
n=0
while [ $n -lt 30 ]; do
  plank "$@"
  n=$((n+1)); sleep 2
done
''', 0o755)
print("edit33 OK")
