# Movimento como linguagem

## Escolher função e intensidade

Classificar o efeito pelo que faz:

| Papel | Exemplos | Como julgar |
|---|---|---|
| Confirmar | seleção, pressionar, salvar | A ação foi percebida imediatamente? |
| Orientar | entrada, continuidade entre estados, indicação de posição | A pessoa entende de onde veio e para onde foi? |
| Demonstrar | montagem, comparação, transformação de um produto | A animação prova a afirmação? |
| Criar atmosfera | textura viva, brilho, respiração | Contribui sem disputar leitura e tarefa? |

Dar prioridade a confirmação e orientação. Concentrar demonstração num momento ou numa exploração pertinente. Atmosfera deve poder desaparecer sem perda de informação.

## Fazer uma partitura curta

Antes de uma sequência composta, registrar: gatilho, alvo, propriedades, início, duração, curva de velocidade, fim, interrupção, alternativa de toque e alternativa sem movimento. Uma tabela curta por cena evita efeitos conflitantes.

Faixas de partida, ajustáveis ao projeto:

- Resposta de um controle: aproximadamente 100–180 ms.
- Retorno ao repouso: 180–300 ms.
- Entrada de um grupo: 350–650 ms, com intervalos de 20–60 ms e limite para o atraso total.
- Mudança de cena ou composição demonstrativa: 600–1200 ms quando a duração ajuda a compreensão.
- Atmosfera lenta: vários segundos, com pouca amplitude e pausa quando invisível.

Não impor esses valores a tudo. A ação funcional deve atualizar de imediato; uma animação demonstrativa longa não justifica travar um botão. Usar `cubic-bezier()` (curva que define aceleração e desaceleração) para definir caráter: encaixe preciso, retorno elástico ou deslizamento suave. Limitar elasticidade em leitura e navegação.

## Entrada: direção e ritmo

Revelar grupos relacionados uma vez ao entrar na área visível. Um pequeno deslocamento mais transparência costuma preservar hierarquia; recortes ou rotação podem marcar cenas especiais. Conteúdo deve estar visível por padrão; ativar o estado inicial oculto só depois de a observação estar pronta.

Atrasos crescentes não podem acumular segundos em listas longas. Agrupar por bloco visível e limitar o atraso máximo. Não esconder texto já na tela até uma sequência de apresentação terminar.

No larperCord há entrada por letra com 17 ms de intervalo, listas com 48 ms, tabelas com 26 ms e recorte de imagens em 850 ms. Esses valores mostram escalas distintas para papéis distintos, não uma receita universal.

## Letras vivas sem sacrificar leitura

Separar palavras para manter quebras naturais e letras para movimento local. Manter uma versão completa e estável disponível para leitura por tecnologia assistiva; as letras decorativas não devem ser anunciadas individualmente.

Se houver caracteres temporários, usá-los numa frase curta, num intervalo breve e sem deslocar o conteúdo. Alterar letras proporcionalmente pode sacudir a composição; reservar largura ou evitar esse efeito. Respeitar acentos e caracteres compostos ao segmentar o texto, por exemplo com `Intl.Segmenter` (recurso que separa caracteres completos e palavras).

Uma frase animada precisa continuar compreensível parada. Não usar troca de caracteres em instruções, preço, validação de formulário ou texto longo. A preferência por menos movimento mostra a frase final diretamente.

## Transformar preservando continuidade

Quando partes mudam de lugar, manter identidade reconhecível e animar entre geometrias, em vez de reconstruir toda a cena a cada instante. A técnica FLIP (medir antes e depois, inverter a diferença e animar o retorno) é útil para galerias, painéis demonstrativos e rearranjos.

Sequência:

1. Medir posições antigas em lote.
2. Aplicar a nova disposição e medir posições finais em lote.
3. Colocar visualmente cada parte de volta na posição antiga usando transformação.
4. Animar a transformação até o estado final.
5. Limpar estilos temporários e liberar qualquer trabalho pendente.

Não animar largura e posição de dezenas de elementos quadro a quadro. Transformações de escala podem distorcer texto; usar um invólucro para geometria e conteúdo interno separado, ou uma sobreposição visual temporária sem duplicar controles acessíveis.

Na demonstração de referência, painéis ganham profundidade, mudam de arranjo e se encaixam: separação aos 0 ms, nova geometria aos 320 ms, retorno de profundidade aos 1120 ms e liberação aos 1650 ms. A posição final é definida uma vez; a transformação traz o painel de volta ao lugar antigo e anima até o novo. Consultar [receitas.md](receitas.md) para as fórmulas.

## Mudanças de visual e ações rápidas

Uma transição pode usar faixas, recorte, dissolução ou continuidade geométrica. Escolher o gesto pela direção estética. Trocar as cores sob uma cobertura é útil, mas cobrir a página inteira a cada alteração pequena pode ser cansativo.

Modelar explicitamente estados como `idle → transitioning → settled`. Se houver nova escolha, cancelar a anterior ou guardar apenas o destino mais recente. Não acumular uma fila de todas as escolhas. Estado final, legenda, seleção e preferência salva precisam concordar.

Limpar temporizadores e animações antigas; tratar cancelamento, elemento removido e preferência por menos movimento ativada no meio. Ao reduzir movimento, concluir imediatamente no destino mais recente. Não depender apenas de `transitionend`, que pode não ocorrer com duração zero ou propriedade interrompida.

## Rolagem que orienta

Usar a rolagem para progresso, item corrente, aproximação de detalhes ou sequência de demonstração. Manter a rolagem nativa. Evitar capturar roda do mouse ou prender o visitante numa cena para revelar texto obrigatório.

Uma imagem lateral pode acompanhar o trecho que cruza uma faixa próxima ao centro da tela. Isso pede observação de elementos e uma correspondência explícita de trecho para imagem. Em tela estreita, inserir as imagens junto ao texto e eliminar a dependência dessa posição lateral.

Para velocidade de rolagem, usar distância dividida pelo tempo; aplicar amortecimento e limites. Não ligar tremor e inclinação intensos diretamente a cada evento. Mudanças de altura por fontes e imagens exigem recalcular o progresso.

## Profundidade e resposta ao ponteiro

Inclinação permanente, reação ao ponteiro e rearranjo precisam de camadas separadas. Para uma cena, a reação pode usar coordenadas normalizadas de -0,5 a 0,5 e amplitudes pequenas. Para um cartão, inclinação total de poucos graus normalmente basta; medir o resultado, não copiar o número.

A leitura de posição ocorre antes das escritas de estilo do quadro. Atualizar no máximo uma vez por quadro e retornar ao repouso ao sair, cancelar gesto, ocultar a aba ou mudar para toque. Não deixar perspectiva ativa em campos de edição.

## Atmosfera com limite

Luz, partículas, ruído e padrões podem reforçar material. Usar área delimitada, baixa opacidade e densidade moderada. Uma textura estática pode produzir o mesmo efeito com menos custo.

No campo de pixels da referência, células são ativadas perto do ponteiro, perdem intensidade e o ciclo para sem células vivas. O desenho é limitado a aproximadamente um quadro a cada 48 ms. É um exemplo de simulação com trabalho finito, não de redesenho permanente de toda a página.

Para telas de alta densidade, limitar a resolução de desenho quando necessário. Não multiplicar custo sem necessidade pela escala física da tela. Pausar fora da área visível e em aba oculta; reduzir quantidade antes de aumentar ferramentas.

## Alternativa completa sem movimento

A preferência `prefers-reduced-motion` (pedido do sistema para reduzir animações) deve remover deslocamento espacial, ciclos, rotação e efeitos intensos. Preservar confirmações por texto, cor, borda e estado final. “Sem movimento” não significa “sem indicação de ação”.

Uma opção de efeitos leves pode manter transições curtas de transparência e desativar perspectiva, partículas e luz. É uma dimensão independente do tema e do modo claro/escuro. Aplicar também a preferência alterada enquanto a página já está aberta.
