---
name: lp-verificacao
description: "Verificar landing pages implementadas contra o plano aprovado: aparência, conteúdo, celular, teclado, ações, formulários, carregamento e desempenho. Usar após construção ou em uma revisão funcional de página existente, com evidências e correções proporcionais."
---

Antes desta etapa, consultar [landing-pages](../landing-pages/SKILL.md) para preferências e correções dos projetos novos, sem usar páginas anteriores ao marco de 2026-11-04 como referência. Respeitar a etapa solicitada e as decisões já aprovadas.


# Verificação

Aplicar `comunicacao-clara`. Ler a proposta aprovada, escopo e alterações. Conferir a página real com ferramentas disponíveis, não apenas o código. Uma revisão pedida sem autorização de edição entrega achados; na produção completa, corrigir dentro do escopo e devolver falhas à etapa responsável.

## Conferir a experiência

- Abrir a página no computador e no celular, incluindo largura estreita que revele cortes e transbordamentos. Inspecionar começo, meio e fim; conferir hierarquia, textos, imagens, cortes, espaços, menu e ação principal contra a direção aprovada. Registrar tamanhos efetivamente usados e capturas quando disponíveis.
- Nas entradas de palavras, conferir se o texto já pode ser visto quando o efeito dispara e se o final da página permite alcançá-lo. Distinguir início antecipado de duração curta; mudar somente o que foi pedido. No celular, conferir espaços entre palavras onde quebras de linha foram ocultadas e adaptar percursos sem prejudicar a leitura.
- Navegar por teclado, conferir foco, controles, títulos, contraste, nomes acessíveis e descrições de imagens. Examinar funcionamento com movimento reduzido quando houver animações. Ferramentas automáticas auxiliam, mas não substituem a navegação real.
- Percorrer a ação principal de ponta a ponta: links, telefone, agendamento, orçamento ou compra conforme o projeto. Não realizar compra, enviar mensagem ou gravar contato real sem autorização; usar ambiente de teste ou parar antes da ação externa, informando exatamente o trecho não verificado.
- Em formulários, testar campos obrigatórios, dados inválidos, estado de envio e falhas de rede em ambiente apropriado. Sucesso só pode ser afirmado quando houver evidência de aceitação pelo destino. Não aceitar como prova apenas uma mensagem exibida no navegador.
- Conferir recursos ausentes, erros do navegador e solicitações falhas. Confirmar que conteúdo provisório não foi confundido com dados reais, que referências a pessoas e resultados são comprovadas e que as condições da oferta estão claras.
- Quando houver mudança de cena, conferir seleção rápida, pausa, retorno e movimento reduzido. Separar resultados de testes da lógica, inspeção no navegador e avaliação do usuário; nenhum substitui silenciosamente o outro.
- Conferir título e descrição da página, estrutura dos títulos e indexação pretendida. Verificar comportamento de links de compartilhamento quando isso fizer parte do escopo.

## Desempenho e verificações do projeto

Executar comandos pertinentes de compilação, análise e testes existentes. Medir carregamento com ferramenta disponível quando possível, registrando condições, endereço, modo local/publicado e limitações. Não inventar pontuação nem prometer resultados por usar Astro. Uma medição local não equivale à experiência de visitantes reais.

Se houver problema, examinar causas concretas como imagens excessivas, scripts desnecessários, fontes ou movimento custoso. Evitar perseguir pontuação com mudanças que prejudiquem o objetivo da página.

## Fechar com evidências

Relacionar cada falha relevante a cenário, consequência, localização e correção. Priorizar ação principal quebrada, conteúdo falso, barreiras de uso e perda importante de leitura antes de detalhes decorativos.

Corrigir ou encaminhar: conteúdo/composição para `lp-estrutura-direcao` com o estilo escolhido; imagens para a base orientar `lp-imagens`; código para `lp-construcao`. Repetir as verificações afetadas, sem ciclos ilimitados. Diante de impedimento externo, seguir no trabalho independente e pedir somente a informação ou acesso realmente necessário.

Para produção completa, registrar em `work/landing-page/verificacao.md`, ou documento equivalente, o que foi conferido, evidências, falhas corrigidas e itens pendentes. Distinguir aprovado, reprovado e não verificado. Não declarar pronta uma página cuja ação essencial permanece quebrada ou não verificada; informar precisamente o estado e o que falta.

Quando houver planejamento, execução ou conferência de movimento nesta etapa, ler [lp-animacoes](../lp-animacoes/SKILL.md) e aplicar somente a parte pertinente.

Quando a etapa envolver identidade ou revisão visual, usar [lp-revisao-visual](../lp-revisao-visual/SKILL.md) para avaliar aparência genérica com evidências, preservando a direção aprovada.
