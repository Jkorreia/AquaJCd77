# Para rever em conjunto

Perguntas concretas para a primeira revisão a dois:

1. **Forma da build comum**: archiso declarativo de raiz, ou manter o
   rebuild sobre squashfs mas com manifesto/skel versionados? Um repo só
   com temas/skels/receitas, ou separar por variante?
2. **Base e desktop da primeira build comum**: Arch + GNOME, Arch + Plasma,
   ou outra combinação que faça sentido para os dois (incluindo init —
   as builds atuais do José são systemd; o Daniel trabalha sobretudo
   non-systemd)?
3. **Manifesto de pacotes**: como fechar e versionar a lista (base,
   desktop, Aqua, extras) para a ISO ser reproduzível?
4. **Skel/configuração**: árvore versionada única com variantes por
   desktop, ou skel por build?
5. **Assets**: ícone/login/wallpapers atuais servem para a comum, ou
   redesenhar já com assinatura dos dois? (Atualização 2026-12-29: o José
   adotou ícone só «Aqua» para todas as releases e login só «Aqua» — a
   sugestão do Daniel de só Aqua enquanto não houver build comum ficou
   assim adotada; assinatura conjunta discute-se quando a build comum
   existir.)
6. **Licença** do repo e dos assets — por decidir pelos dois.
7. **Gate de prova**: o checklist QEMU + hardware em
   `como-se-constroi.md` chega, ou acrescentar testes automáticos
   (boot smoke test, verificação de capabilities/permissões no squashfs)?

Nada aqui está decidido além do nome, do ícone só «Aqua» e das regras em
`estado-e-regras.md`. Editar este ficheiro com as decisões à medida que
forem tomadas.
