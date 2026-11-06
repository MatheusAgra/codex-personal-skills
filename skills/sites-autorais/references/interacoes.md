# Interações e acabamento

## Estado é parte do desenho

Para um componente, definir apenas os estados que fazem sentido: repouso, ponteiro sobre o elemento, foco por teclado, pressionado, selecionado, indisponível, ocupado, sucesso e erro. Não confundir seleção persistente com resposta passageira ao ponteiro.

A sintaxe correta é `:hover` (estado com ponteiro sobre o elemento), não `::hover`. `::before` e `::after` são camadas decorativas dos estilos. Em instruções ao usuário, explicar a diferença sem transformar isso numa correção desnecessária do vocabulário dele.

Um botão precisa ser botão; um destino precisa ser link. Acrescentar animação a um bloco genérico não cria semântica, foco ou uso por teclado. Uma seleção deve ter rótulo e estado anunciado; a cor sozinha não basta.

## Matriz de respostas

| Elemento | Resposta visual coerente | Foco e toque | Limite |
|---|---|---|---|
| Ação principal | contraste, pressão ou pequeno encaixe | mesma clareza no foco e confirmação ao toque | alvo não foge do dedo ou ponteiro |
| Navegação | marcador contínuo ou sublinhado contextual | página atual permanece indicada | não depender do ponteiro para orientar |
| Cartão explorável | borda, revelação de detalhe, profundidade leve | detalhe acessível por foco ou botão explícito | texto principal sempre disponível |
| Comparador | recorte entre estados no mesmo enquadramento | controle arrastável e operável por teclas | não fingir comparação de imagens incompatíveis |
| Arquivo editável | mudança refletida, posição de erro, restaurar | campo nativo e operação previsível | entrada inválida não apaga trabalho válido |
| Resultado de ação | mudança de estado e mensagem curta | anúncio discreto de sucesso ou erro | confirmação não rouba foco sem motivo |

## Resposta ao ponteiro sem instabilidade

Permitir efeitos contínuos apenas quando o dispositivo indica ponteiro preciso e capacidade de passar sobre elementos. Respeitar menos movimento. Não simular esse comportamento prendendo o primeiro toque para apenas mostrar o estado.

Para inclinação e reflexo: converter posição para coordenadas relativas ao elemento, aplicar amplitude limitada e mover uma camada visual interna. A área interativa externa fica estável. Isso também evita que medir o retângulo já transformado alimente um movimento cada vez maior.

Para atração de botão: usar ganho pequeno, deslocamento limitado e invólucro interativo imóvel. Nunca mover o elemento de modo que dificulte clicar. Não aplicar a campos, ações de confirmação importantes ou controles densos. O efeito é opcional, não um requisito de qualidade.

Desacoplar efeito de foco e efeito de ponteiro: foco precisa de uma indicação nítida e estável. Ao sair, desfocar, cancelar gesto ou trocar dispositivo, retirar estilos temporários sem apagar estados selecionados.

## Camadas decorativas

Usar `::before` e `::after` para halo, filete, brilho, sublinhado ou textura leve. Definir posição e limite da camada; usar `pointer-events: none`; conferir empilhamento e recorte.

Informação essencial não fica em `content:`. Não colocar preço, rótulo, alerta ou instrução só nessa camada. Evitar sombras e transparências que eliminem contraste de foco. Elementos puramente decorativos criados no documento recebem `aria-hidden="true"` quando apropriado.

## Comparar por recorte

Colocar duas representações no mesmo enquadramento. Uma camada fica inteira; outra é recortada por uma variável de posição entre 0 e 100%. Uma linha divisória pode indicar a posição. A comparação precisa ter correspondência espacial para o recorte ser informativo.

Na referência, esse mecanismo demonstra claro/escuro e volta ao estado de repouso quando o ponteiro sai. Para um comparador cujo ajuste é a tarefa, manter a escolha do usuário e oferecer um controle de faixa com nome e valores compreensíveis. Não impor o retorno automático só porque a referência faz isso numa prévia.

## Indicador compartilhado de navegação

Um único marcador pode deslizar entre itens medindo posição e largura de cada link. Não animar todos os links como se fossem seleção. Recalcular após mudança de fonte, largura ou idioma. No foco, mover o marcador ou mostrar um sublinhado igualmente claro. Ao sair, voltar à página atual, se existir.

## Personagem ou objeto com personalidade

Uma ilustração pode cumprir três papéis: assinar a marca, responder a uma ação e informar contexto. No larperCord, o mascote colore com o tema, reage ao ponteiro e percorre o progresso de leitura. O valor está na integração, não na obrigação de usar mascote.

Em outro projeto, uma amostra, uma peça, uma etiqueta ou um instrumento pode ocupar esse papel. Criar poucas respostas consistentes. Não inventar falas que interrompam a leitura nem transformar o elemento num botão sem rótulo. Se for só decorativo, não entrar na ordem de teclado.

## Busca e comandos

Uma busca por comandos ajuda sites com muitas páginas ou ações. Um site curto pode precisar apenas de boa navegação. Não adicionar uma janela de comandos apenas como sinal de sofisticação.

Quando justificado, contemplar abrir, pesquisar, escolher, executar, fechar e devolver foco. Preservar ordem previsível, nome do controle, indicação da seleção e resultado vazio. Um atalho complementa um botão visível; não substituir navegação por conhecimento de teclado.

Usar recursos nativos ou componentes acessíveis existentes quando couberem. Se a janela for modal, impedir acesso acidental ao conteúdo de trás, gerir foco e permitir Esc. Se não for modal, não aprisionar foco. Não capturar atalhos comuns dentro de editores sem uma razão funcional.

## Edição e demonstração

Se houver demonstração editável, oferecer exemplo inicial, efeito visível da mudança, restaurar e erro localizado. Separar analisar entrada de atualizar a cena: só substituir o último resultado válido após validação bem-sucedida.

Diferenciar erro de sintaxe, recurso não suportado e conteúdo vazio. “Sucesso” não deve aparecer junto de uma falha invisível. A referência possui componentes não suportados no editor; isso é limite observado, não acabamento a copiar.

## Toque e acesso ao detalhe

Toda informação descoberta pelo ponteiro deve existir também numa interação intencional ou no conteúdo. Comparação usa controle explícito; detalhes de produto usam abrir/fechar; descrições importantes ficam visíveis. Conferir rolagem sem gestos capturados, tamanhos adequados de alvo e contraste durante pressionamento.

Ao criar um controle que se arrasta, decidir quais gestos pertencem ao controle e quais pertencem à rolagem. Tratar cancelamento do gesto e perda de captura. Não bloquear rolagem vertical da página inteira para viabilizar um pequeno enfeite.
