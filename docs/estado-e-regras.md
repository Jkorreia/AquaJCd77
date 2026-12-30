# Estado e regras (2026-12-30)

## Linhas

- **AquaJC** — linha própria do José. Builds atuais: Arch + GNOME,
  Arch + Plasma completo e openSUSE Tumbleweed + GNOME (AquaJC SUSE),
  além de variantes experimentais/leves fora do âmbito comum.
- **AquaJCd77** — projeto comum José + Daniel. Nome definido em
  2026-12-27; **build comum ainda não existe**.
  Este repo é o passo para ela existir com código revisto pelos dois.

## Identidade aprovada

- Ícone só «Aqua» (sem JC): `assets/icone-aqua.webp` — regra do José de
  2026-12-29 para todas as releases, substituindo os ícones AquaJC/AquaJCd77
  nas releases. Os nomes das linhas AquaJC/AquaJCd77 não mudam.
- Login simples, cor simples, só «Aqua» (2026-12-29), fundo anterior;
  fundo novo só no wallpaper. Na versão GNOME, emblema GNOME original e
  «GNOME» no canto superior esquerdo; no SUSE (openSUSE Tumbleweed, não
  Arch) sem ícone no canto.
- Logo moderno (conceito da direita): `assets/logo-aqua-moderno.webp`.
- 12 wallpapers atuais em `assets/wallpapers/`; evitar muitos tons
  vermelhos — o tema é Aqua. Wallpapers originais da Apple nunca entram
  numa ISO; a coleção é gerada em estilo macOS.

## Regras de comportamento

- pt-PT desde o primeiro arranque: língua, teclado e menus, no live, no
  instalador e no sistema instalado.
- Login para e espera (sem autologin nas builds principais), imagem de
  login diferente do wallpaper do ambiente.
- Dock de vidro estilo macOS com zoom/magnificação, programas fixados,
  Mostrar Aplicações, tooltips com o nome do programa.
- Botões semáforo (fechar/minimizar/maximizar) funcionais e arrastáveis.
- Arch: Octopi com ícone original + Notifier na barra superior, sudo a
  funcionar, multilib/AUR, yay ligado por omissão no Octopi (GNOME e
  Plasma), Flathub ligado por omissão onde a base o suporta.
- DNS Google IPv4 e IPv6 em todas as ligações (eficácia IPv6 ainda não
  provada em todos os casos — ver limites).
- Calamares onde a base o suporta; onde não suporta, o substituto é
  nomeado às claras, nunca trocado em silêncio.
- Sem atalho para assistentes de IA em nenhuma versão.

## O que está provado / não provado

Prova atual é sobretudo em QEMU (CPU limitada ao baseline alvo): login
pt-PT que para, desktop/dock, instalador, instalação substituindo
partição, boot instalado e desligar gráfico foram exercidos nas builds
Arch recentes, com gaps nomeados por build (ex.: pesquisa AUR dentro do
Octopi não exercida em QEMU; hardware real — WiFi, touchpad, Ventoy/UEFI
nas máquinas do José — só fica provado quando ele testa).

Correções em curso nas builds próprias (2026-12-28/29), relevantes para a
build comum: persistência do wallpaper escolhido após reiniciar (GNOME a
corrigir, Plasma a verificar, SUSE confirmado ok pelo José) e demora do
Plank a aparecer no Plasma. Os scripts `edit33`/`edit34` em
`receitas/arch-plasma/` são essa frente.

## Baseline de hardware

Verificar sempre o baseline de CPU da base contra as máquinas alvo antes
de construir: uma base x86-64-v2 já fez kernel panic numa máquina do José;
as builds atuais assentam em x86-64 v1.
