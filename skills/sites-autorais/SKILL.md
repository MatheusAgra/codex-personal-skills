---
name: sites-autorais
description: Criar ou refinar sites com identidade visual própria, composição expressiva, animações coordenadas, respostas ao ponteiro e temas que mudam além das cores. Aplicar quando o usuário pedir direção criativa, interações marcantes ou riqueza visual inspirada no larperCord; não usar para reprodução exata dele nem para ajustes sem relação com apresentação.
---

# Sites autorais

Criar uma experiência cuja forma, movimento e comportamento expressem a proposta daquele site. O repertório foi extraído do larperCord; a finalidade é transferir o raciocínio e os mecanismos para projetos diferentes. Usar o pedido, a marca e o conteúdo do projeto como fonte de identidade.

## Começar pelo que precisa ser comunicado

Inspecionar o projeto existente e as referências fornecidas antes de propor substituições. Identificar público, ação principal, conteúdo real, restrições e decisões já autorizadas. Conservar o conjunto de ferramentas do projeto, salvo razão concreta para mudar.

Se a direção visual ainda estiver em aberto e afetar o resultado, apresentar duas possibilidades concretas, explicar a diferença prática e pedir uma escolha curta. Aproveitar decisões anteriores; não pedir aprovação para cada espaçamento ou duração. Enquanto a escolha estiver pendente, fazer apenas trabalho que não dependa dela. Se o usuário delegar a direção, escolher, justificar brevemente e executar.

Para trabalho novo ou mudança de identidade, ler [direcao-criativa.md](references/direcao-criativa.md) e [composicao.md](references/composicao.md). Para refinar um efeito ou componente existente, ir direto à referência pertinente e preservar a direção já definida.

## Construir um sistema de expressão

Definir uma frase orientadora: “Este site faz ___ parecer ___ por meio de ___”. Traduzir a frase em letras, proporção, densidade, materiais, composição e comportamento. Escolher um gesto principal reconhecível e alguns apoios; efeitos decorativos não substituem uma ideia.

Fazer uma amostra representativa com conteúdo real: abertura, uma seção de prova e um controle interativo. Ela deve funcionar parada antes de receber efeitos. Quando o trabalho já estiver autorizado, usar essa amostra para verificar a direção e continuar a implementação; não tratá-la como uma entrega final incompleta.

Associar os recursos à necessidade do projeto:

| Necessidade | Ler e aplicar |
|---|---|
| Criar conceito, diferença estética e assinatura própria | [Direção criativa](references/direcao-criativa.md) |
| Dispor conteúdo, construir ritmo e adaptar ao celular | [Composição](references/composicao.md) |
| Coordenar entradas, rolagem, transformações e efeitos ambientais | [Movimento](references/movimento.md) |
| Criar respostas ao ponteiro, foco, toque, comparação e controles | [Interações](references/interacoes.md) |
| Mudar identidade, materiais, letras e disposição por tema | [Temas e estados](references/temas.md) |
| Escolher efeitos, materiais e combinações por função | [Repertório](references/repertorio.md) |
| Implementar mecanismos concretos sem biblioteca obrigatória | [Receitas técnicas](references/receitas.md) |
| Organizar código, controlar custo e verificar o resultado | [Engenharia e validação](references/engenharia-validacao.md) |
| Entender o que foi observado no site de referência | [Origem e transferência](references/origem.md) |

Abrir as referências quando forem necessárias; não carregar o catálogo inteiro para um ajuste pontual.

## Regras que mudam o resultado

- Demonstrar uma afirmação importante com uma ação ou prova visual pertinente: rearranjo para flexibilidade, comparação para diferença, escala para quantidade. A cena deve explicar o produto daquele projeto.
- Preservar a hierarquia de atenção. Se fundo, título e demonstração competirem ao mesmo tempo, reduzir o movimento secundário. Uma abertura forte não exige uma página inteira com o mesmo volume.
- Criar uma linguagem de movimento: comportamento de entrada, resposta à ação e encerramento coerentes. Cada efeito precisa de gatilho, estado final, interrupção e alternativa sem movimento.
- Tratar temas como direções de apresentação, não só paletas. Quando houver mais de um tema, mudar dimensões com sentido: letras, composição, cantos, bordas, textura, iconografia ou movimento. Manter conteúdo, tarefas e identidade reconhecíveis. Não acrescentar seletor de temas se o pedido não pedir nem se beneficiar disso.
- Usar `:hover` (estado com o ponteiro sobre o elemento) junto de foco visível e alternativas de toque. `::before` e `::after` (camadas visuais criadas pelos estilos) servem a enfeites; informações e controles precisam existir no conteúdo acessível.
- Tratar carregamento, vazio, erro, sucesso, seleção, foco e indisponibilidade como partes do desenho. Não entregar botões cenográficos quando a tarefa exige funcionamento.
- Distinguir cenas decorativas e demonstrações das tarefas reais. Uma animação não pode deslocar o alvo durante o clique, apagar o foco, impedir leitura nem bloquear a ação principal.
- Manter conteúdo legível sem código de interação; respeitar menos movimento, toque e teclado; pausar trabalho invisível. Preservar uma alternativa completa quando um efeito não for suportado.
- Reutilizar princípios e técnicas; criar textos, motivos e cenas adequados ao usuário. Não transportar automaticamente o roxo, o mascote, o terminal, os textos ou as telas do larperCord. Se o pedido for copiá-lo fielmente, usar uma rotina de reprodução específica.

## Concluir pelo resultado visível

Aplicar [engenharia-validacao.md](references/engenharia-validacao.md) às partes alteradas. Conferir composição em tela grande e pequena, estados interativos e movimento real no navegador quando disponível. Testar mudanças rápidas de tema e interrupções quando houver transições compostas. Capturas estáticas não provam animação funcionando.

Se houver falha, corrigir o cenário observado e verificar de novo; não declarar perfeição por ter validado a estrutura da skill ou executado uma compilação. Informar de forma curta o que foi criado, o que foi verificado e qualquer limitação material. A entrega deve cumprir o pedido do site, sem expor processos internos ao visitante.
