# Origem, evidência e transferência

## O que sustenta esta skill

Referência: [larperCord](https://rshacudevidro.github.io/larperCord/), código público de [RshaCuDeVidro/larperCord](https://github.com/RshaCuDeVidro/larperCord), revisão `202198b8988f3c7ec9583b37e95e39d0713d895d`, coletada em 06/11/2026.

O endereço publicado recusou conexão no ambiente do estudo. Foram examinados os arquivos públicos e executada uma cópia local, incluindo troca de tema, modo claro, busca, editor, idioma, guia e largura de celular. A análise do código cobre mecanismos além da amostra visual; não significa que todas as combinações foram testadas no navegador.

A skill é independente da cópia local e da skill anterior: suas instruções e receitas bastam para aplicar as técnicas em outro computador. Os links a seguir servem à rastreabilidade, não precisam ser abertos em toda execução. Esta skill não inclui nem exige as imagens, fontes ou ilustrações do site original.

Os fatos abaixo foram observados no código. A interpretação criativa e as recomendações para novos sites são sínteses deste estudo, não declarações do autor sobre seu processo.

## Mecanismos observados

| Observação | Fonte na revisão estudada | Princípio transferível |
|---|---|---|
| A abertura mostra a interface se desmontando e reorganizando | [morph.js](https://github.com/RshaCuDeVidro/larperCord/blob/202198b8988f3c7ec9583b37e95e39d0713d895d/docs/assets/site/morph.js) | Fazer a demonstração representar a principal promessa do produto |
| Posições finais são aplicadas e uma transformação simula a posição anterior | `morph.js`, funções `place`, `depth`, `morphTo` | Preservar identidade das partes durante mudança de disposição |
| Cores, fontes de título, cantos, efeitos e arranjos variam com os temas | [gen_site.py](https://github.com/RshaCuDeVidro/larperCord/blob/202198b8988f3c7ec9583b37e95e39d0713d895d/tools/gen_site.py), `load_themes`, `FLAVOR`, `BRAND` | Tema como gramática de apresentação, com definições compartilhadas |
| Preferência é aplicada antes da primeira pintura | [boot.js](https://github.com/RshaCuDeVidro/larperCord/blob/202198b8988f3c7ec9583b37e95e39d0713d895d/docs/assets/site/boot.js) | Resolver estado inicial sem piscar para uma aparência intermediária |
| Letras, navegação, mascote, luz e cartões respondem ao ponteiro | [site.js](https://github.com/RshaCuDeVidro/larperCord/blob/202198b8988f3c7ec9583b37e95e39d0713d895d/docs/assets/site/site.js), blocos de ponteiro e movimento | Construir respostas pequenas com uma linguagem comum |
| A metade clara da imagem acompanha o ponteiro | `site.js`, bloco da galeria; [site.css](https://github.com/RshaCuDeVidro/larperCord/blob/202198b8988f3c7ec9583b37e95e39d0713d895d/docs/assets/site/site.css), `.tcard-shots` | Comparar mantendo o mesmo enquadramento |
| A imagem destacada acompanha o trecho próximo ao centro da tela | `site.js`, bloco do tour; `site.css`, regras abaixo de 900 px | Vincular a prova ao texto e mudar a solução no celular |
| O mascote muda de cor e percorre o progresso da leitura | `site.js`, blocos de mascote e barra; `site.css`, `.ma`, `.buddy` | Um elemento de identidade também pode informar estado |
| O editor altera uma representação simplificada e preserva resultado em erro de sintaxe | [playground.js](https://github.com/RshaCuDeVidro/larperCord/blob/202198b8988f3c7ec9583b37e95e39d0713d895d/docs/assets/site/playground.js), `parse`, `render`, `load` | Transformar afirmações em experimentação compreensível |
| Há busca por páginas, seções, ações e temas | `site.js`, bloco da paleta | Integrar navegação e ações quando a quantidade de opções justificar |
| Cenas fora da tela são pausadas e o campo de pixels pode parar por completo | `site.js`, blocos de pixels, modo leve e visibilidade | Planejar quando não executar efeitos |
| Diferentes famílias locais sustentam direções distintas | `site.css`, declarações `@font-face` e regras `data-display` | Letras, proporção e material têm tanto peso quanto cor |
| Editor e demonstração carregam recursos sob demanda | `playground.js`, observação de visibilidade; `site.js`, abertura da busca | Carregar trabalho na ocasião em que produz valor |

## O que deve ser adaptado, não reproduzido como regra

A referência usa preto, magenta, ciano, letras pixeladas, terminal, ruído e mascote por uma identidade específica. Outra marca pode pedir tinta, fotografia e transições quase imóveis. As duas podem ter o mesmo cuidado de concepção e implementação.

O texto fala em 11 temas do aplicativo; o seletor oferece esses 11 mais `larper`, visual próprio do site. Isso é uma característica do produto original, não uma meta de quantidade para sites novos.

O ciclo automático da demonstração não altera o tema selecionado da página. Esse detalhe é importante para separar prévia e decisão; não exige que outros sites tenham ciclos automáticos.

## Limites que a skill não deve herdar

- Alguns arquivos do editor mostram componentes não suportados; um site novo deve tratar claramente seus próprios limites.
- Algumas respostas ao ponteiro não oferecem por si o mesmo detalhe ao toque; a implementação nova precisa de acesso equivalente.
- Alguns ciclos e controles da referência são adequados a uma demonstração específica. Reavaliar pausa, foco e duração no novo contexto.
- O cálculo de perseguição em parte do código depende de ganho por quadro. As receitas usam tempo decorrido para maior consistência.
- A folha de estilos acumula redefinições de etapas anteriores. Na implementação nova, organizar regras por função para evitar valores contraditórios.
- O modo leve da referência usa amostras de fluidez; o limiar não deve virar diagnóstico universal de desempenho.

## Fronteira com reprodução fiel

Usar esta skill para criar sites diferentes com técnicas e raciocínio relacionados. Para reproduzir os arquivos e o comportamento da revisão estudada, a skill separada `larpercord-recreate` continua apropriada. A menção a ela esclarece escopo; não é uma dependência necessária para usar `sites-autorais`.
