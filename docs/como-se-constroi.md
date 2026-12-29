# Como se constrói hoje — e os limites

## Método atual: rebuild sobre ISO anterior

Não há ainda uma receita declarativa de raiz (archiso/profiledef,
manifesto fechado de pacotes, skel versionado). Cada ISO nova nasce da
anterior:

1. **Extrair** o `airootfs.sfs` sob fakeroot, preservando donos/modos/
   symlinks; registar capabilities (`security.capability`) antes de mexer.
2. **Editar** o rootfs com os scripts em `receitas/` (Python, substituições
   dirigidas + escrita de ficheiros de configuração/assets). Os scripts
   assumem a estrutura concreta do rootfs de onde partiram e uma pasta de
   trabalho local indicada por `AQUA_ISO_WORK`; não correm sozinhos num
   clone limpo — são o registo fiel do que foi aplicado, para revisão.
3. **Repor xattrs** de capability (`receitas/comum/set_xattrs.py`) na mesma
   sessão fakeroot da compressão — sem isto, binários como `newuidmap`
   perdem capabilities em silêncio.
4. **Recomprimir** squashfs xz (BCJ x86, bloco 1M) e regenerar
   `airootfs.sha512`.
5. **Remontar a ISO** com xorriso em modo modify sobre a ISO original,
   substituindo `airootfs.sfs` + `airootfs.sha512` e reaproveitando o boot
   BIOS+UEFI (`-boot_image any replay`).
6. **Provar** em QEMU o caminho completo do utilizador antes de entregar:
   boot live, login que para, desktop/dock/tooltips, Mostrar Aplicações,
   fechar/arrastar janelas, instalador a partir do desktop, instalação
   substituindo partição, boot instalado, wallpaper mudado a sobreviver a
   reinício, desligar gráfico a desligar mesmo. Gate de upload: item
   exercitável em emulação ou fica provado ou fica nomeado como gap
   aceite explicitamente; hardware real é residual declarado.

Cada rebuild demora cerca de uma hora (compressão + prova).

## Limites / dívida conhecida

- Receitas não idempotentes nem declarativas; dependem do rootfs anterior.
- Sem manifesto único de pacotes versionado — a lista vive dentro do
  squashfs e nos scripts de edição.
- Configuração do utilizador semeada por skel/dconf dentro do rootfs, não
  como árvore versionada separada.
- Assets gerados (wallpapers/login) versionados aqui como imagens finais,
  sem os prompts/parâmetros de geração.
- Prova QEMU não garante as máquinas reais (gráficas antigas, WiFi,
  touchpad, Ventoy).

## Direção proposta para a build comum

Transformar, em conjunto, o rebuild numa build reproduzível: manifesto de
pacotes + skel + assets versionados e um comando que gere a ISO de raiz
(archiso ou equivalente), mantendo o gate de prova acima. É a decisão
central a tomar a dois — ver `para-rever.md`.
