# Engenharia e verificação do resultado

## Organizar por responsabilidade

Separar conteúdo, definições de apresentação, aplicação do estado e efeitos. Componentes recebem estado por contratos claros; a demonstração não deve controlar secretamente preferências globais. Uma página simples pode usar funções e arquivos pequenos; não criar infraestrutura além da necessidade.

Adotar o conjunto de ferramentas existente. Preferir estilos para estados simples, observação de visibilidade para entradas e cálculo no navegador para reações contínuas. Uma biblioteca de animação se justifica quando resolve sequências, interrupção ou integração já necessárias; não instalá-la só porque o resultado deve ser expressivo.

Criar dados e aparência a partir de uma fonte compartilhada quando isso evita divergência: definição de tema alimenta aplicação e prévia; conteúdo de comparação alimenta gráfico e texto; registro de páginas alimenta navegação e busca. Evitar gerar dados fictícios para preencher uma demonstração que promete resultado real.

## Orçar o custo dos efeitos

Não confundir animação suave numa máquina com baixo custo. Identificar quais regiões fazem trabalho contínuo, quais propriedades animam e quantas camadas são criadas. Transformação e transparência frequentemente custam menos que recalcular a disposição, mas não são gratuitas: área grande, sombras, desfoque e camadas demais ainda pesam.

- Ler posições em lote antes de escrever estilos; evitar alternar medição e mutação dentro de uma lista grande.
- Atualizar ponteiro e rolagem no máximo uma vez por quadro quando necessário.
- Usar `will-change` (aviso de transformação futura) apenas em elementos que precisam dele e retirar depois quando couber. Não promover cada cartão permanentemente.
- Observar seções para pausar cenas fora da tela; observar visibilidade da aba para suspender ciclos e retomar corretamente.
- Desligar ciclos quando chegam ao repouso. Encerrar temporizadores, observadores e eventos ao desmontar componentes.
- Carregar demonstrações pesadas e índices quando necessários; reservar dimensões para imagens e vídeo.
- Reduzir resolução, partículas, camadas e desfoque antes de complicar o código para compensar custo excessivo.

Um modo leve pode ser oferecido ou ativado após medições repetidas de lentidão. Escolha explícita do usuário tem precedência. Uma única amostra ruim durante carregamento não prova que o dispositivo é fraco; não usar quantidade de quadros como diagnóstico definitivo. A referência amostra poucos intervalos e exige repetição; aproveitar o princípio de cautela, não o limiar fixo de 28 quadros.

## Acesso e alternativas

Usar nomes, estados, foco e controles nativos compatíveis com a tarefa. Não remover indicação de foco para preservar uma estética. Uma camada decorativa não intercepta clique nem entra na leitura. Se dividir títulos por letras, preservar uma versão estável e completa para quem usa leitor de tela.

Dar ao toque e ao teclado acesso a detalhes e ações descobertos pelo ponteiro. Respeitar a preferência por menos movimento na abertura e durante o uso. Ciclos longos de conteúdo e demonstrações precisam de uma forma de pausar quando forem apresentados ao visitante; não depender apenas de ele manter o mouse parado sobre a cena.

Sem código de interação ou com um recurso não suportado, o conteúdo e a ação principal continuam disponíveis. Uma implementação parcialmente carregada não pode deixar a página em transparência zero. Se a experiência exigir código para funcionar, mostrar um estado claro e utilizável, em vez de fingir funcionamento.

## Revisão estética

Examinar o site com o conteúdo e o tamanho reais. Verificar relações, não uma lista de efeitos:

| Dimensão | Evidência de qualidade | Motivo para revisar |
|---|---|---|
| Conceito | decisões derivam da proposta específica | aparência intercambiável com qualquer produto |
| Composição | entrada clara, alinhamentos e alternância de ritmo | todas as seções repetem o mesmo bloco |
| Letras | papéis distintos e leitura confortável | fonte especial usada sem limite nem contraste |
| Materiais | textura, borda e profundidade expressam a direção | vidro, ruído ou gradiente sem função |
| Movimento | explica, orienta e confirma | espetáculo que atrasa a tarefa |
| Interações | pequenos estados completos e alvos estáveis | bonito apenas em repouso ou só com mouse |
| Temas | diferença de gramática com conteúdo consistente | várias cores com as mesmas decisões em tudo |
| Continuidade | abertura e restante pertencem ao mesmo sistema | abertura vistosa seguida de conteúdo genérico |

A revisão deve levar a correções concretas. Não declarar “criativo” ou “premium” como substituto de evidência visual. Se uma decisão parecer errada, explicar a consequência e propor ajuste.

## Verificação funcional proporcional à alteração

No navegador, quando disponível:

1. Usar tela larga e estreita; conferir títulos, largura de leitura, ordem, imagens, controles e barras fixas. Procurar transbordamento e ação encoberta.
2. Experimentar ponteiro, teclado e toque ou sua simulação. Conferir foco, pressionamento, seleção, retorno ao repouso, gestos cancelados e estados vazios/erro/sucesso quando existentes.
3. Observar uma sequência inteira e interrompê-la. Fazer escolhas rápidas, sair da área, trocar tamanho e ocultar/retomar aba. O último estado solicitado deve prevalecer.
4. Ativar menos movimento e conferir alternativa completa. Se a preferência mudar durante uma cena, não deixar transformações e temporizadores antigos ativos.
5. Recarregar e navegar entre páginas quando houver preferências persistentes. Checar armazenamento inválido ou indisponível se a alteração depender dele.
6. Conferir console e arquivos de imagem/fonte. Verificar funcionamento real de destinos e formulários dentro do escopo autorizado.

Para temas, cobrir todas as direções publicadas, seus modos e estados relevantes. Para uma mudança pontual, testar os cenários que ela afeta; não repetir toda a auditoria sem motivo.

Testes automáticos são úteis para regras com falhas discretas: destino mais recente vence, análise inválida não apaga versão válida, normalização de coordenadas, restauração de preferência. Uma alteração simples de espaço não exige uma bateria de testes. Usar as verificações existentes do projeto.

## Evidência visual e encerramento

Guardar capturas representativas da composição, incluindo tela estreita quando relevante. Para movimento, observar o comportamento ou registrar um vídeo curto se houver ferramenta disponível. Uma imagem congelada pode capturar a transição e parecer defeito; identificar estado e instante antes de concluir.

Comparações visuais precisam do mesmo tema, modo, fonte carregada, escala, largura e posição de rolagem. Relógios, ponteiro e cenas automáticas variam. Comparar o estado final e a trajetória relevante, não exigir igualdade de um instante aleatório.

Concluir quando a direção autorizada estiver implementada, as tarefas funcionarem e os cenários afetados estiverem conferidos. Não parar numa amostra se o pedido era o site completo. Relatar limitações de ferramenta e verificações não realizadas sem atribuir uma qualidade que não foi demonstrada.
