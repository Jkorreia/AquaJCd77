p="./plasma-work/rootfs/usr/local/bin/aqua-plasma-wallpaper"
s=open(p).read()
old="""  grep -E '^Image=' "$APPLETS" 2>/dev/null | grep -vE 'wallpaper-sistema-plasma|Image=(Next|Default)?[[:space:]]*$|/usr/share/wallpapers/' | grep -q ."""
new="""  # Qualquer imagem diferente da predefinida Aqua e de Next/vazio e
  # escolha do utilizador (inclui pacotes Aqua em /usr/share/wallpapers/).
  grep -E '^Image=' "$APPLETS" 2>/dev/null | grep -vE 'wallpaper-sistema-plasma|Image=(Next|Default)?[[:space:]]*$' | grep -q ."""
assert old in s
s=s.replace(old,new)
# esperar mais pelo plasmashell em hardware lento (so 1a sessao, background)
s=s.replace("while [ $i -lt 120 ]; do","while [ $i -lt 360 ]; do")
s=s.replace("# Esperar o plasmashell responder (sem sleep fixo; max ~60s, passo 0.5s)","# Esperar o plasmashell responder (sem sleep fixo; max ~180s, passo 0.5s)")
open(p,"w").write(s)
print("edit34 OK")
