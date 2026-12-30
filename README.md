# AquaJCd77

Projeto comum de **José Correia** e **Daniel Azevedo** para rever e melhorar
juntos as builds Aqua.

> **Estado honesto (2026-12-29): ainda não há uma build comum fechada.**
> O que existe são as builds próprias do José (linha **AquaJC**, sobretudo
> Arch + GNOME e Arch + Plasma). Este repositório abre as receitas, os assets
> e as regras atuais à revisão dos dois, para a primeira build comum nascer
> de código que ambos veem — não de uma ISO entregue já feita.

![Ícone Aqua](assets/icone-aqua.webp)

## O que está aqui

| Pasta | Conteúdo |
|---|---|
| `docs/` | Estado, regras de design/comportamento, como se constrói hoje e o que falta |
| `receitas/arch-gnome/` | Scripts de edição do rootfs da build Arch + GNOME mais recente |
| `receitas/arch-plasma/` | Scripts de edição do rootfs da build Arch + Plasma mais recente |
| `receitas/comum/` | Utilitários partilhados do processo de rebuild |
| `assets/` | Ícone só «Aqua» (regra de 2026-12-29, todas as releases), login simples só «Aqua», logo moderno e os 12 wallpapers atuais |

## O que **não** está aqui (de propósito)

- ISOs, squashfs (`airootfs.sfs`), discos de prova QEMU — são grandes e
  reproduzíveis a partir das receitas, não são fonte.
- A linha própria do José fora do projeto comum (outras bases/desktops e
  variantes pessoais) — entra aqui só o que os dois decidirem tornar comum.
- Projetos paralelos de cada um (ficheiros separados, fora deste repo).

## Como as ISOs são construídas hoje (resumo)

Hoje **não há um `archiso`/mkarchiso declarativo** que gere a ISO de raiz.
O processo atual é um *rebuild* sobre uma ISO Aqua anterior:

1. Extrair o `airootfs.sfs` da ISO anterior preservando donos, modos,
   symlinks e capabilities (fakeroot).
2. Aplicar os scripts de edição em `receitas/` sobre o rootfs extraído
   (nome/branding, login, wallpapers, dock, Octopi/yay, Flathub, DNS, …).
3. Repor os xattrs de capability (`receitas/comum/set_xattrs.py`) na mesma
   sessão fakeroot e recomprimir o squashfs (xz, BCJ x86).
4. Gerar o novo `airootfs.sha512` e remontar a ISO com xorriso em modo
   modify, reutilizando a estrutura de boot BIOS+UEFI da ISO original.
5. Provar o caminho completo em QEMU (login que para, desktop/dock,
   instalador Calamares, instalação, boot instalado, desligar) antes de
   entregar. Prova em QEMU **não** garante hardware real.

Limites conhecidos deste método — é aqui que a revisão conjunta mais pode
ajudar: as receitas assumem um rootfs anterior concreto (não são
idempotentes nem declarativas), dependem de caminhos da pasta de trabalho
local (`AQUA_ISO_WORK`), e a lista de pacotes não está fechada num manifesto
único versionado. Ver `docs/como-se-constroi.md`.

## Regras atuais das builds

pt-PT (língua, teclado e menus) desde o primeiro arranque; login que para
para iniciar sessão, só «Aqua», com imagem simples e ícone definido, e wallpaper de
ambiente diferente; dock de vidro estilo macOS com zoom, programas fixados
e botão Mostrar Aplicações; botões semáforo que fecham e arrastam; nas
variantes Arch, Octopi original + Notifier, sudo a funcionar, multilib/AUR
com yay ligado por omissão no Octopi e Flathub ligado por omissão; DNS
Google IPv4+IPv6; instalador Calamares onde a base o suporta, substitutos
nomeados às claras onde não suporta. Detalhe e estado de prova em
`docs/estado-e-regras.md`.

## Para rever / melhorar

Daniel: vasculha à vontade. Perguntas concretas onde a tua leitura ajuda já
estão em `docs/para-rever.md` — sobretudo como transformar estas receitas de
rebuild numa build comum reproduzível (manifesto de pacotes, skel versionado,
um comando de build), sem perder o comportamento que já está provado.

## Licença

**Por decidir** pelos dois autores antes de qualquer publicação. Até lá,
nenhuma licença é concedida por este repositório.
