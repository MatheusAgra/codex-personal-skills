---
name: larpercord-recreate
description: Recriar fielmente o site larperCord de rshacudevidro.github.io/larperCord, incluindo seus 12 visuais, modos claro e escuro, demonstrações interativas e guias em inglês e português. Usar também ao adaptar esse site como referência explícita. Inclui cópia local completa da versão estudada.
---

# Recriar larperCord

Reproduzir a versão de 6 de novembro de 2026 preservada nesta pasta. O objetivo é fidelidade ao site, não recriar o aplicativo Discord nem redesenhar a página. Não prometer igualdade com versões futuras da página publicada.

## Restaurar o site completo

1. Localizar esta pasta a partir do caminho deste `SKILL.md`. Todos os caminhos abaixo são relativos a ela; não dependem da máquina original.
2. Ler [references/study.md](references/study.md) para entender estrutura, interações e limites observados.
3. Escolher uma pasta de saída conforme o pedido. Para uma reprodução integral, usar os arquivos originais, sem reescrevê-los em outro conjunto de ferramentas:

```bash
python scripts/restore_site.py --output CAMINHO_DO_PROJETO
python scripts/verify_site.py --project CAMINHO_DO_PROJETO
python scripts/serve_site.py --project CAMINHO_DO_PROJETO --port 8000
```

Usar `python3` ou `py -3` quando esse for o comando do Python 3 na máquina. Os três utilitários usam apenas recursos incluídos no Python 3.9 ou mais recente. O destino precisa estar vazio. O site estará em `http://127.0.0.1:8000/larperCord/` e em `/larperCord/pt/`. Para encerrar, usar Ctrl+C no terminal.

A pasta `docs/` restaurada contém o site pronto; basta servi-la como arquivos estáticos (arquivos entregues diretamente ao navegador). Não requer instalação de pacotes, acesso à internet ou compilação do aplicativo. A internet só é necessária para destinos externos e consulta da última versão disponível.

## Alterar ou reconstruir em outro projeto

- Ler [references/implementation.md](references/implementation.md) antes de modificar estrutura ou comportamento. Consultar [references/catalog.json](references/catalog.json) para rotas, seções, cores e inventário.
- Os arquivos exatos estão em `assets/upstream/`. Usá-los como referência principal, acima de descrições e capturas. `references/screenshots/` mostra estados pontuais da cópia local, não uma comparação com a página remota.
- Editar `site/landing.html` para textos da página inicial, `site/guide/{en,pt}/*.md` para os guias próprios e `themes/*.kdl` para temas. Os guias de temas, extensões e integração com editores usam fontes adicionais descritas na referência.
- Regenerar no projeto restaurado com `python tools/gen_site.py`. Não executar o gerador dentro da skill; preservar a cópia de referência. `docs/assets/site/site.css`, `site.js`, `boot.js`, `playground.js` e `morph.js` são editados diretamente; os demais arquivos de dados são gerados.
- Preservar fontes locais, imagens, vídeos, desenhos do mascote, ordem de estilos e de scripts, `data-root`, `data-lang`, atalhos, armazenamento de preferências e os 11 temas do aplicativo mais o visual `larper` do site. Os modos claro e escuro não são só inversão de cores.
- Se o usuário exigir outro conjunto de ferramentas, transferir os arquivos visuais e os comportamentos existentes, mantendo as rotas relativas. Evitar recriar ilustrações com aproximações e substituir fontes.
- O prefixo original `/larperCord/` é fixo na página 404 e nos endereços de divulgação. Ao hospedar em outro endereço, ajustar esses pontos de forma explícita; não mudar os destinos originais por suposição. Publicar externamente só quando solicitado.

## Verificar a fidelidade

Ler [references/acceptance.md](references/acceptance.md). Antes de alterar qualquer arquivo, a verificação deve confirmar que a restauração é idêntica à cópia preservada. Depois de alterações intencionais, usar `--links-only` e examinar as diferenças conscientemente.

Conferir no navegador página inicial, guia e editor; alternância dos temas e modos; idioma; busca por comandos; adaptação a larguras diferentes; fontes e imagens locais; restauração das preferências após recarregar. Não confundir a demonstração desenhada em três dimensões com a imagem real do aplicativo mais abaixo. A captura de uma única tela não representa o site inteiro.

Relatar o que foi verificado e o que ficou sem comparação. Detalhes de procedência, versão, dependências externas e limitações conhecidas estão em `references/study.md`. Preservar autoria e avisos de licença existentes nos arquivos.
