# Composição e ritmo

## Organizar pelo argumento

Montar a sequência conforme o que o visitante precisa compreender e decidir. Uma estrutura útil para apresentação é: promessa clara → prova concreta → exploração ou diferenciação → confiança → ação. Alterar essa sequência quando o conteúdo pedir. Um catálogo, ferramenta ou publicação não precisa herdar a narrativa de uma página de lançamento.

No larperCord, abertura interativa, comparação de memória, editor e galeria cumprem papéis diferentes. O aprendizado transferível é alternar modos de compreender: ver, comparar, experimentar e ler. Evitar uma sequência inteira de cartões iguais com títulos diferentes.

Antes de desenhar, atribuir a cada seção uma pergunta do visitante e uma prova. Se duas seções respondem à mesma pergunta com a mesma forma, fundir ou diferenciar por motivo concreto.

## Hierarquia e proporções

Definir uma largura para leitura e outra para cenas, tabelas ou obras. O texto não precisa ocupar toda a área disponível. Aberturas podem usar duas massas com pesos desiguais, uma imagem dominante ou uma composição central; escolher pela relação entre mensagem e prova.

Usar escala com limites em vez de aumentar tudo proporcionalmente:

```css
.page-shell {
  width: min(100% - 2 * var(--page-gutter), var(--content-max));
  margin-inline: auto;
}
.section { padding-block: clamp(3.5rem, 8vw, 8rem); }
.prose { max-inline-size: 64ch; }
.heading { font-size: clamp(2.5rem, 5vw, 5.5rem); }
```

Essas medidas são pontos de partida, não dimensões obrigatórias. Escolher valores após testar a fonte e o conteúdo. `clamp()` (limite mínimo, valor variável e limite máximo) serve a escala, não resolve composição por si.

Criar alinhamentos compartilhados, depois desvios deliberados. Um selo sobreposto, uma legenda deslocada ou uma faixa inclinada precisa dialogar com uma linha, margem ou assunto. Assimetrias aleatórias dificultam ler a hierarquia.

## Ritmo de página

Alternar densidade e silêncio, enquadramento amplo e detalhe, superfície aberta e bloco delimitado. Reservar mais espaço para mudança de assunto do que para itens do mesmo grupo. Fazer o ritmo sobreviver sem fundos coloridos ou efeitos.

Usar repetição para comparação; variação para mudança de papel. Onze temas comparáveis justificam cartões consistentes; onze argumentos diferentes não exigem onze cartões. Uma tabela pode ser mais expressiva e honesta que barras inventadas.

Letras auxiliares, números de seção, legendas e marcadores devem ajudar orientação. Não preencher todas as margens com etiquetas de aparência técnica sem informação útil.

## Planos e profundidade

Separar o conteúdo em planos com funções claras: fundo atmosférico, conteúdo, demonstração, controles e avisos. Definir uma ordem de empilhamento pequena. Enfeites recebem `pointer-events: none` para não interceptar cliques.

Perspectiva funciona melhor numa cena delimitada com objeto reconhecível. Usar elementos aninhados para separar:

```text
área que define perspectiva
  inclinação permanente da composição
    inclinação que responde ao ponteiro
      escala de enquadramento
        objeto e suas partes animadas
```

Assim uma animação não apaga a transformação da outra. A cena precisa reservar altura no documento; um objeto posicionado fora do fluxo não pode deixar a seção vazia ou saltar quando carrega.

Uma simulação que usa coordenadas internas fixas pode ser escalada para caber numa demonstração; páginas de texto e controles reais devem reorganizar seu conteúdo. Não reduzir um site inteiro a uma miniatura para caber no celular.

## Adaptar a disposição ao conteúdo

Escolher os pontos de mudança observando quando o título, o menu, a imagem ou a demonstração deixam de caber, não apenas por modelos de aparelho. Usar unidades relativas, colunas que podem encolher e `min-width: 0` nos filhos quando necessário.

No celular:

- Priorizar promessa, ação e prova; empilhar sem exigir o primeiro clique fora de uma longa cena decorativa.
- Transformar imagens fixas ao lado da leitura em imagens junto ao trecho correspondente.
- Fazer galerias e editor caberem de forma explorável; preservar contexto e controles.
- Manter acesso às mesmas tarefas sem depender do ponteiro ou de gesto escondido.
- Evitar que barra fixa, teclado virtual ou cabeçalho cubram ações e foco.

A ordem visual deve acompanhar a ordem lógica do conteúdo. Não inverter regiões interativas apenas com estilos quando isso criar uma ordem de teclado diferente do que se vê. Mudar agrupamento e composição pode ser melhor que trocar regiões inteiras de lugar.

## Tipografia que aguenta movimento e troca de tema

Reservar espaço para linha digitada, legenda e nome variável. Testar a palavra mais longa no seletor e o maior título no menor tamanho. Não mascarar todos os problemas com `overflow: hidden`.

Fontes alteram largura, altura e quebras. Conferir pesos realmente disponíveis; evitar simulação involuntária de negrito ou itálico. Quando uma troca de fonte fizer parte do conceito, definir larguras, limites de título e espaçamentos por direção estética.

Conteúdo longo: manter coluna de leitura, listas e tabelas utilizáveis. A expressividade deve ajudar o leitor a encontrar informação. O tratamento da abertura não precisa se repetir em cada parágrafo.
