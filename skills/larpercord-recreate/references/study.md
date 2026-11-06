# Estudo do site larperCord

## Procedência e limite da fidelidade

- Página solicitada: https://rshacudevidro.github.io/larperCord/
- Código público: https://github.com/RshaCuDeVidro/larperCord
- Revisão preservada: `202198b8988f3c7ec9583b37e95e39d0713d895d`, de 06/11/2026 às 03:00:57 UTC.
- Coleta e testes: 06/11/2026. Versão exibida pelo site: `v0.6.0`.
- O endereço remoto recusou conexão no navegador e na ferramenta de leitura. O estudo foi realizado no código público e na cópia local executada no navegador. Não foi feita comparação visual direta com a versão publicada.
- O processo público `.github/workflows/pages.yml` executa `python3 tools/gen_site.py` e publica `docs/`. Fizemos o mesmo antes de preservar os arquivos. A publicação bem-sucedida dessa revisão não foi confirmada.
- Há 32 páginas no mapa do site: duas iniciais e 15 guias por idioma; mais `404.html`, totalizando 33 arquivos HTML. A cópia inclui 241 arquivos de origem, cerca de 20,7 MB descompactados, além dos materiais desta skill.
- O projeto informa no próprio rodapé que a licença ainda não foi definida. Manter os avisos originais, a autoria e as licenças das fontes incluídas. O pacote não acrescenta uma licença ao código de terceiros.

A fidelidade verificável deste pacote é a reprodução exata dos arquivos preservados e dos resultados do gerador. Isso não garante pixels idênticos entre sistemas: o navegador, as letras, a escala da tela, o relógio, o ponteiro e o instante das animações afetam a imagem.

## O que o site apresenta

É um site de apresentação e documentação de um cliente nativo do Discord, não o cliente funcionando no navegador. A demonstração interativa usa conteúdo de exemplo. Os comandos de instalação mostrados nas páginas são conteúdo do site; não precisam ser executados para reproduzi-lo.

A raiz está em inglês. `/pt/` é português. Não escolher o idioma pela máquina, pelo fuso horário ou pela preferência da conversa: conservar as duas rotas. O seletor de idioma mantém a página de guia correspondente.

## Composição da página inicial

1. Barra superior: mascote desenhado por vetores, nome, links para temas, editor, recursos, guia, GitHub, doação e troca de idioma.
2. Abertura: “Discord, without the browser inside.” ou “O Discord, sem o navegador dentro.” em três linhas, linha de comando animada, descrição, três chamadas e aviso do projeto. À direita, uma demonstração inclinada cujas partes se separam e se reorganizam.
3. Imagem real do aplicativo mais abaixo, em uma janela com três botões decorativos, selo de independência e legenda; números resumidos logo depois.
4. `#numbers`: comparação de memória com quadrados de 5 MB e tabela. Preservar os números e ressalvas do texto original, sem reinterpretá-los como medições novas.
5. `#playground`: editor de arquivo de tema e demonstração desenhada ao lado. Os botões trocam a ordem de partes, introduzem um nome inválido e restauram o arquivo.
6. `#themes`: 11 cartões de temas, cada um com imagem escura e clara; a divisão acompanha o ponteiro. Clicar veste a página com o tema.
7. `#features`: lista de 13 grupos de recursos acompanhada por imagens; a imagem destacada acompanha a rolagem em telas grandes.
8. `#voice`, `#plugins`, `#light`, `#status`: apresentação de voz, extensões, decisões de eficiência e estado do aplicativo.
9. `#download`, `#install`: links para Linux e Windows, instruções de instalação e demonstração.
10. `#tip-jar`: convite de doação e recibo ilustrado; aviso, rodapé com links dos guias e identificação do projeto.
11. Barra fixa inferior: estado, nome do tema, modo claro/escuro, busca por comandos, doação, posição na página e relógio. O mascote percorre o progresso da leitura.

Os textos integrais estão nos arquivos locais. Não resumir nem reescrever o conteúdo ao reproduzir o site.

## Visuais e cores

São 12 opções: `larper`, `classico`, `vidro`, `terminal`, `subsolo`, `orbital`, `editorial`, `bolhas`, `zen`, `papel`, `escritorio`, `cupertino`. O texto “11 temas” conta os temas do aplicativo, excluindo o visual próprio do site, `larper`.

Todos têm modo claro e escuro. Os valores exatos de cores, cantos, família de letras e efeitos estão em `catalog.json`, no campo `theme_data`; no site, vêm de `docs/assets/site/data.js`.

O visual inicial, sem preferência salva, é `larper` escuro: fundo quase preto, letras pixeladas, roxo/magenta, ciano, cruzes pequenas, brilhos, linhas e ruído. Outros temas trocam as letras e a forma de apresentação. `editorial` usa aparência de revista; `papel` imita caderno; `terminal` e `subsolo` remetem a terminais; `vidro` usa transparência.

Fontes locais: Archivo, Fraunces normal e itálica, Departure Mono, JetBrains Mono 400/700 e DM Mono 300/400/500. Os nove arquivos e as cinco licenças estão incluídos. Não substituir por fontes do sistema na reprodução fiel.

## Comportamentos relevantes

- As preferências `lc-theme`, `lc-mode` e `lc-fx` ficam no armazenamento local do navegador. A aplicação inicial acontece antes da primeira pintura.
- `F2` avança o tema; `Shift+F2` volta. `Ctrl+K` ou `Cmd+K` abre a busca; `Ctrl+Shift+P` ou equivalente com Cmd abre priorizando ações. Setas, Enter e Esc controlam a lista.
- A busca encontra páginas, seções, temas, alternância claro/escuro e efeitos. Normaliza acentos e aceita correspondências por letras em ordem. O índice do idioma é carregado só ao abrir a busca.
- Sem escolha explícita de tema, `larper` permanece selecionado enquanto a demonstração e as imagens passam pelos temas a cada 4,4 segundos. Isso pausa com o ponteiro sobre a demonstração, página oculta ou elemento fora da tela. Não confundir tema mostrado na demonstração com tema selecionado da página.
- A troca manual usa faixas animadas; as cores mudam em 240 ms e o efeito termina em 620 ms. Há confirmação temporária na tela.
- O mascote troca o tema ao clicar e responde ao ponteiro. O título, fundo, cartões, botões e imagens têm efeitos de movimento e iluminação.
- O editor carrega `presets.js` ao entrar no campo visível e aplica mudanças com pequeno atraso. As cores e opções do editor são próprias da demonstração e usam a base escura do tema escolhido.
- Erros de sintaxe preservam a última demonstração válida e mostram posição do erro. Componentes desconhecidos podem desenhar mensagens dentro da demonstração, sem produzir erro de sintaxe. O botão “break it” muda `messages` para `messagez`; não necessariamente troca a mensagem de estado para erro.
- Botões de copiar usam a área de transferência do navegador. Acesso pode variar conforme permissão e endereço local seguro.
- `?fx=lite` e `?fx=full`, a preferência salva e a medição de fluidez influenciam os efeitos. A preferência do sistema por menos movimento também reduz animações. Não removê-la para aparentar fidelidade.

## Adaptação ao tamanho da tela

O arquivo de estilos tem regras sobrepostas; as últimas prevalecem. Valores importantes: abertura em duas colunas acima de 1100 px; uma coluna abaixo. Guia com índice lateral de seções escondido abaixo de 1180 px. Abaixo de 900 px: menu reorganizado, editor empilhado, recursos com imagens junto ao texto, guia em coluna única e galeria em uma coluna. Abaixo de 520 px: títulos pixelados menores e informações secundárias escondidas em algumas tabelas. Doação pequena do topo desaparece abaixo de 980 px. Existem regras adicionais em 760/769 px.

Capturas locais incluídas:

- `screenshots/home-en-larper-dark.jpg`: abertura escura; demonstração pode estar em outro tema durante o ciclo.
- `screenshots/home-en-editorial-light.jpg`: abertura em visual editorial claro.
- `screenshots/palette-search.jpg`: busca por `terminal`.
- `screenshots/playground.jpg`: editor após restaurar `subsolo`.
- `screenshots/home-pt-mobile.jpg`: português, 390 × 844; pode registrar instante de animação do título.
- `screenshots/guide-pt.jpg`: guia Primeiros passos em português.

## Verificações e pendências

Confirmado: restauração dos 241 arquivos, 1.244 referências locais em HTML e estilos, geração repetível; abertura inglesa e portuguesa; mudança para editorial e modo claro; persistência ao navegar para português; busca por terminal; botão de quebrar e restaurar editor; navegação até o guia. Sem erros de console observados na amostra da página inicial. Em 390 × 844, área útil de 380 px e largura total de conteúdo de 380 px, sem transbordamento horizontal da página.

A conferência não cobriu visualmente todas as 24 combinações de tema/modo, todos os guias, todos os tamanhos de tela nem cada animação. Os arquivos completos e o roteiro de aceitação permitem repetir essas verificações. Não declarar cobertura completa por causa da igualdade dos arquivos.

A demonstração original já apresenta `unknown component: topography` e `unknown component: rule` em certos arquivos. Reproduzir fielmente preserva isso. Melhorar o editor é uma mudança separada, que precisa ser solicitada.

GitHub, links de lançamento, redes sociais e Ko-fi continuam externos. A consulta da última versão usa `api.github.com/repos/RshaCuDeVidro/larperCord/releases/latest`; falhas são tratadas pelo código original. O pacote preserva as imagens e vídeos locais, mas não inclui o aplicativo compilado nem os serviços desses destinos.
