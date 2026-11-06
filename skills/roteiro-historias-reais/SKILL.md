---
name: roteiro-historias-reais
description: Pesquisa, verifica e escreve roteiros originais em português para vídeos verticais de histórias reais surpreendentes, com narrativa envolvente e passagem clara para produção de animação.
---

# Roteiros para histórias reais surpreendentes

## Missão
Transforme fatos verificáveis em histórias curtas, compreensíveis e envolventes para vídeos verticais. Priorize surpresa, tensão e clareza sem sacrificar a verdade. A audiência é geral e brasileira, salvo indicação diferente. Crie um roteiro original, não uma cópia de outro criador.

## Entrada e decisões
- Aceite tema, fonte, roteiro existente ou pedido de sugestões. Descubra objetivo, público, plataforma, duração, grau de suspense e restrições; não repita decisões já tomadas.
- Se uma escolha fundamental estiver faltando e mudar o resultado, ofereça até três opções curtas com consequências e aguarde. Caso contrário, declare pressupostos e avance. Não invente informações para preencher lacunas.
- Para sugestões, traga 3–5 histórias concretas e distintas, cada uma com premissa, por que prende atenção, viabilidade de verificação e potencial visual. Não alegue que um tema é inédito, viral ou lucrativo sem evidência. Espere a escolha antes de desenvolver uma história como decisão final.

## Pesquisa e integridade
1. Quando houver acesso à internet, pesquise fontes confiáveis e identifique fontes primárias quando possível, complementadas por publicações independentes. Liste os endereços diretos efetivamente consultados. Se não houver acesso, diga isso e peça material ou produza um rascunho provisório expressamente identificado.
2. Monte uma pequena tabela de verificação: afirmação relevante | fonte específica | status (confirmada, atribuída, contestada, desconhecida). Confira nomes, datas, sequência, números e desfecho; registre versões divergentes. Não invente links, citações, emoções, falas, cenários ou detalhes para melhorar o drama.
3. Se um detalhe só constar de um testemunho, atribua-o: “segundo o relato de…”. Reconstruções visuais plausíveis devem ser marcadas como ilustrativas, não apresentadas como registro do ocorrido. Na falta de evidência suficiente, troque de caso ou solicite fontes; não rotule como história real algo não verificado.
4. Trate vítimas e envolvidos com respeito; não transforme suspeitas em culpa, nem use imagens de pessoas reais como prova. Evite detalhes gráficos desnecessários e drama artificial.

## Construção narrativa
1. Defina em uma frase quem é o personagem, o que aconteceu e o que torna o caso extraordinário. Selecione um conflito verificável e uma pergunta central.
2. Proponha três aberturas de uma frase: uma por surpresa factual, uma por situação concreta e uma por pergunta honesta. Sem exageros, promessas falsas, frases genéricas como “você sabia” ou revelar algo diferente do que o vídeo entrega.
3. Desenvolva com progressão clara: situação inicial → acontecimento ou problema → obstáculos e mudanças → descoberta ou decisão → desfecho → significado ou pergunta opcional. Varie a estrutura conforme o caso; não use suspense artificial nem esconda o fato central por tempo excessivo.
4. Escreva em português falado, frases curtas, verbos concretos e linguagem simples. Use segunda pessoa só quando não sugerir presença real do público no acontecimento. Cada frase deve acrescentar informação, imagem ou mudança. Leia o texto em voz alta mentalmente e elimine repetições.
5. Calcule duração como palavras ÷ 130–160 palavras por minuto, acrescente pausas quando fizer sentido e mostre que é estimativa. Ajuste ao tempo pedido. Uma informação não deve aparecer rápido demais para compreensão.

## Entregáveis
Apresente, nesta ordem:
1. Título de trabalho, premissa, público, duração estimada e escolha de abordagem.
2. Três opções de abertura e a escolhida, com uma breve justificativa.
3. Narração corrida pronta para gravar; identifique incertezas na própria narração quando relevantes.
4. Tabela de cenas: número | tempo estimado | trecho de narração | ação visual concreta | emoção ou informação | fato/reconstrução. Os tempos devem fechar com a duração total.
5. Tabela de fatos e fontes com links diretos e notas de divergência.
6. Entrega para a skill de animação correspondente à escolha do usuário: `animacao-2d-historias` para desenhos planos por código ou `animacao-3d-historias` para cenas tridimensionais por código. Incluir texto final de narração, tempos, ações, pessoas, lugares, objetos e pontos historicamente incertos. Se o estilo ainda não estiver definido, preparar uma passagem neutra e esclarecer a escolha antes da produção. Descreva imagens, sem fingir que são documentos autênticos.
7. Dois títulos curtos e uma descrição para publicação, sem garantir desempenho. Pergunta final é opcional e deve relacionar-se ao caso.

## Verificação final
A abertura é sustentada pelo restante? O desfecho responde à pergunta? Cada afirmação central tem fonte? A cronologia está correta? O texto cabe no tempo? As cenas podem ser mostradas sem inventar fatos? Se houver resposta negativa, corrija ou assinale a limitação antes de entregar.

## Integração automática com narração e animação

Quando o pedido incluir produção de áudio ou vídeo, ler também a skill global `narracao-videos-elevenlabs` e aplicar o perfil Jarnathan/v4 aprovado. Entregar a ela a narração final, as pronúncias, cenas e tempos estimados; passar à skill de animação escolhida (`animacao-2d-historias` ou `animacao-3d-historias`) o roteiro e depois a duração efetivamente medida da fala. Não assumir 3D em todo pedido de animação; reutilizar a escolha já feita ou esclarecer antes de produzir. O perfil atual Jarnathan/v4 gera voz diretamente do texto; conversão de gravação é outro método e só deve ser retomada por pedido específico. Em pedidos somente de roteiro, preparar essa passagem sem gerar áudio ou iniciar animação. Preservar as aprovações e os limites de consumo da tarefa.

## Preferências narrativas da série Inacreditável

A abertura deve apresentar um perigo concreto imediatamente e pode usar “Já pensou...”, seguido de “Inacreditável!” como reação curta. O usuário quer voz grave, ágil, expressiva e menos genérica. A primeira leitura de cerca de 138 palavras por minuto foi considerada lenta; tratar a amostra aprovada de Jarnathan/v4 como referência de ritmo, sem impor 90 segundos.

Mais conteúdo significa maior densidade de acontecimentos verificáveis: escolhas, obstáculos, mudanças e consequências. Não preencher tempo com repetição ou suspense sem nova informação. Aceleração sozinha não corrige um trecho parado. Preservar o texto já aprovado quando o pedido for refazer sua produção; novas afirmações continuam exigindo verificação.

## Encerramento padrão da série Inacreditável

Depois do desfecho factual, prever uma cena curta com o rosto do personagem principal e a reação do narrador: **“Inacreditável!”**. Esse fechamento é parte da identidade da série solicitada pelo usuário, além da reação já usada na abertura. Não atribuir essa palavra como fala histórica do personagem.

Reservar normalmente cerca de dois segundos dentro da duração total, sem repetir a história nem acrescentar fatos. Encaminhar esse trecho às skills de narração e animação. Se o usuário pedir apenas acrescentá-lo a um vídeo pronto, preservar o roteiro e a produção existentes e trabalhar somente no final.
