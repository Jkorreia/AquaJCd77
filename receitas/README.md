# Receitas — proveniência

Scripts tal como aplicados às builds próprias mais recentes do José,
com caminhos locais substituídos por `AQUA_ISO_WORK`/relativos. Não são
um build system: assumem um rootfs extraído de uma ISO Aqua anterior
(ver `../docs/como-se-constroi.md`).

- `arch-gnome/edit_aquajc_gnome_20261227.py` — nome/ícone AquaJC, login
  simples, 12 wallpapers, Flathub ligado, AUR/yay no Octopi.
- `arch-gnome/edit_aquajc_gnome_20261228.py` — correção seguinte do GNOME.
- `arch-plasma/edit31_aquajc_20261227.py` — regras novas no Plasma
  (Flathub, yay, Ollama −30%, wallpapers/login).
- `arch-plasma/edit33_wallpaper_plank_20261229.py` e
  `edit34_wallpaper_guard.py` — persistência de wallpaper e demora do
  Plank (frente em curso, ainda não fechada em hardware).
- `comum/set_xattrs.py` — repõe xattrs de capability antes de comprimir.
