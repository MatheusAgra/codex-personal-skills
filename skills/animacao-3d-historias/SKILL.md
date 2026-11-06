---
name: animacao-3d-historias
description: Planeja e produz vídeos em animação 3D por código, com modelagem, personagens, materiais, luzes, câmeras e renderização de cenas tridimensionais. Usar para histórias com visual 3D; para desenhos planos e recortes articulados, usar animacao-2d-historias.
---

# Animação 3D por código para histórias

## Missão e limites
Converta um roteiro em cenas tridimensionais animadas por código, prontas para edição. Para histórias reais, parta de um roteiro verificado. Adote visual 3D (cenas com volume, luz e profundidade), estilizado e legível para celular, com personagens e cenários consistentes, adequado ao tom da história. Aplicar `comunicacao-clara` em conjunto.

Esta skill é específica de animação 3D. Quando o usuário escolher desenhos planos ou partes articuladas em 2D (animação sem modelagem tridimensional), usar `animacao-2d-historias`. Se a escolha ainda não existir e mudar o resultado, esclarecer antes de produzir; não encaminhar toda animação automaticamente para 3D.

O caminho principal é criar e animar a geometria por código e produzir as imagens em um ambiente tridimensional disponível. Aparência 3D não prova modelagem em geometria 3D: geração de vídeo por inteligência artificial é um caminho diferente, aplicável quando solicitado ou autorizado, e não deve ser apresentado como produção 3D por código.

Uma skill fornece instruções; ela não instala softwares, cria acesso a serviços, gera vídeo por si só nem garante continuidade ou fidelidade histórica. Examine as ferramentas reais do ambiente e declare o que consegue entregar. Nunca afirme que um vídeo foi criado, renderizado ou testado sem executar e conferir a saída. Preserve o roteiro, fontes, duração, incertezas e limites de orçamento fornecidos.

## Entradas e escolhas
- Receba narração final, divisão em cenas e fontes da skill `roteiro-historias-reais`, ou ajude o usuário a fornecê-las. Para histórias reais, marque as reconstituições e nunca trate detalhes visuais inventados como evidência.
- Verifique público, duração, orientação, estilo, ferramenta, orçamento, voz e grau de autonomia. Se decisões fundamentais estiverem indefinidas, ofereça opções simples e aguarde escolha; se não estiverem, prossiga sem repetir perguntas. Não assuma compra, cadastro ou serviço pago.
- Sugira 9:16 para vídeo vertical, composição segura para legendas e controles da plataforma e 24 ou 30 quadros por segundo conforme o projeto; mantenha as escolhas consistentes. Duração por plano é uma proposta, não regra de plataforma.

## Selecione um caminho realizável
A. **3D por código e renderização (produção das imagens a partir da cena):** se houver um programa como Blender ou uma biblioteca tridimensional utilizável, gere cenas por código, modele os objetos, configure materiais, iluminação, câmera e movimentos e produza um trecho de teste antes do vídeo. Investigue os recursos reais antes de escolher. Formas simples e movimentos automáticos não garantem qualidade de estúdio; confira uma amostra. Não instale software ou contrate serviço sem autorização apropriada.
B. **Clipes gerados com aparência 3D:** somente quando esse caminho estiver solicitado ou autorizado, verifique quais geradores de imagem e vídeo estão de fato disponíveis, custos, duração, licença comercial e condições. Produza referências de personagem e cenário, gere imagem inicial e anime em clipes curtos, um movimento principal por plano. Caso haja geração de imagem mas não de vídeo, entregue imagens e instruções; informe que ainda não há animação. Não apresente esses clipes como geometria 3D animada por código.
C. **Somente preparação:** se faltar um ambiente 3D utilizável para o caminho pedido, entregue o planejamento e o código que puderem ser preparados, declarando o que falta para produzir o vídeo. Não substitua automaticamente o pedido por clipes gerados. Não descreva uma sequência de imagens como animação pronta.

## Organização da produção 3D por código

Separar personagens, cenários, objetos e movimentos dos dados de cada cena. Reutilizar modelos e materiais com identificações estáveis; manter escala, pontos de articulação e objetos segurados coerentes. Calcular o movimento pelo tempo do quadro para permitir produzir cenas fora de ordem sem mudar o resultado.

Definir poses e ações de corpo, rosto, mãos e câmera com intenção, evitando a mesma oscilação em todas as cenas. Para contatos, controlar o ponto de encontro e conferir todo o intervalo. Usar as regras específicas de mãos e proporções registradas abaixo.

Produzir por cena e guardar a configuração, as versões do código e as entradas necessárias para repetir o resultado. Reaproveitar materiais e resultados intermediários válidos; refazer cenas afetadas por mudanças. Conferir uma cena representativa na definição final antes de multiplicar a produção e juntar as cenas com a narração medida.

## Direção visual
Crie uma ficha visual reutilizável: estilo, proporções, materiais, paleta, iluminação, ambiente, época e roupas; identifique personagens por aparência, idade aproximada apenas se documentada, roupas, cores e objetos fixos. Marque quando a aparência for uma representação genérica. Evite copiar personagens, marcas, vozes ou identidade visual de um criador. Consistência visual deve ser conferida, não presumida.

Priorize enquadramentos claros, ações visíveis e profundidade. Misture plano geral para localização, plano médio para ação e detalhe para revelar informação. Um plano deve mostrar um acontecimento principal; evite acúmulo de movimentos e cortes sem função. Use movimento de câmera suave e motivado, exceto quando o contexto pedir outro ritmo. Reserve espaço visual para legendas e evite textos gerados dentro da imagem.

## Planejamento por cena
Construa uma tabela com ID | início/fim e duração | narração exata | objetivo narrativo | personagem/cenário/objetos | enquadramento | ação e movimento de câmera | som | origem factual/reconstituição | referências. Garanta cobertura integral sem lacunas nem sobreposições involuntárias; o tempo de fala deve caber. Separe quadros complexos e mantenha continuidade de roupa, posição, direção de movimento, hora do dia e cenário.

Para cada cena produzida por código, definir ou entregar conforme a etapa pedida: modelos reutilizados; posição e escala; materiais e luzes; câmera; poses e ações com tempos; contato entre objetos; intervalo de quadros; alternativa mais simples para ações difíceis. Preservar código editável e instruções reais de execução.

Somente no caminho de geração de clipes, entregar também:
1. Prompt de imagem inicial em inglês ou português conforme a ferramenta: sujeito, época e local documentados, posição, composição, luz, estilo e proporção. Use apenas dados verificados; nomeie lacunas.
2. Prompt de animação separado: ação principal, movimento de câmera, ritmo e elementos que devem permanecer estáveis. Na geração de vídeo a partir de uma imagem, concentre o texto na ação e no movimento e use a imagem como base visual. Não presuma suporte a funções ou campos específicos.
3. Referências a reutilizar, duração e orientação. Inclua restrições negativas apenas se o serviço as aceitar; não invente parâmetros de ferramenta.
4. Uma alternativa simplificada para falhas de consistência ou custo elevado.

## Execução e edição
Se a ferramenta permitir, gere primeiro uma cena-piloto e inspecione legibilidade, movimentos, anatomia, continuidade e aderência ao fato antes de produzir o restante. Faça as correções necessárias. Depois monte os clipes na ordem com narração, legendas legíveis, transições discretas, sons e música com direitos comerciais verificados. Não imite pessoa real sem autorização nem afirme que uma voz sintética é voz autêntica. Se tiver ferramentas de renderização, exporte arquivo e verifique abertura, duração, orientação, áudio e começo/fim. Caso contrário entregue instruções e relate explicitamente o que falta.

## Entrega e revisão
Entregue conforme a etapa autorizada: ficha visual; tabela temporal completa; referências de personagem e cenário; plano de áudio/legenda e edição; lista de materiais efetivamente produzidos; restrições e custo somente se verificado; fontes históricas e marcação de reconstituição quando a história for real. No caminho por código, incluir fontes editáveis, modelos, configuração e instruções de execução; no caminho de geração de clipes, incluir os textos usados para orientar cada geração. Quando houver vídeo pronto, inclua arquivo e parâmetros verificados. Quando não houver, identifique o próximo passo concreto e o software necessário, sem fingir execução.

## Integração automática com roteiro e narração

Em pedidos de vídeo narrado, ler `narracao-videos-elevenlabs` e usar o perfil Jarnathan/v4 aprovado para a etapa de voz, respeitando instruções mais recentes do usuário. Para histórias reais, usar também `roteiro-historias-reais`; não impor pesquisa histórica a animação fictícia. Se já houver narração aprovada, reaproveitá-la. Medir a duração real antes de fechar cenas e legendas; nunca cortar uma fala longa para caber no vídeo. O perfil atual Jarnathan/v4 gera fala diretamente do texto; o antigo caminho Adam por conversão só se aplica quando explicitamente retomado. Ativar essas instruções automaticamente quando pertinentes não autoriza cobrança ou publicação fora do pedido atual.

## Preferências e métodos validados para Inacreditável

- O usuário aprovou a correspondência entre fala, cenas e palavras das legendas, mas considerou o ritmo lento. Fechar a duração pela nova narração Jarnathan/v4, com planos e movimentos mais ágeis, sem simplesmente acelerar o vídeo antigo inteiro. Encurtar repetições visuais e dar a cada plano uma ação ou informação; preservar uma pausa curta de revelação quando servir ao caso.
- Não inserir na imagem os avisos “reconstituição animada” ou “voz sintética”, por pedido explícito do usuário. Guardar a origem dos fatos e o caráter ilustrativo no material de produção; não apresentar as imagens como registro documental.
- Mãos que atravessam uma à outra são falha de execução. Para apertos, pegadas e contato, planejar aproximação, primeiro contato e fechamento separadamente. Usar limites geométricos ou uma pose mais simples quando necessário. Conferir todo o intervalo, com imagens intermediárias e uma verificação de distância quando houver geometria calculável; começo, meio e fim sozinhos não bastam. Não justificar interseções como estilo.
- Aparência e proporções genéricas do personagem não são evidência sobre o corpo da pessoa real. Ajustar proporções por legibilidade e direção visual sem inventar uma justificativa histórica.
- A referência de legenda é [o reel enviado pelo usuário](https://www.instagram.com/reel/DfFrhY4yOAN/). Ela foi inspecionada: frases curtas, letras brancas grossas, fundo escuro ajustado à largura e cantos arredondados, com pouca informação por troca. A fonte exata não foi identificada. Ler [references/legendas-inacreditavel.json](references/legendas-inacreditavel.json) para a aproximação adotada e distinguir a referência pedida de uma fonte exata aprovada. Evitar retomar o destaque verde da primeira versão sem novo pedido.
- Manter a legenda numa área segura para celular, sem cobrir a ação essencial. Transformar os tempos das palavras quando o áudio mudar e conferir a versão final com escrita; não apenas os planos sem legenda.

## Encerramento padrão da série Inacreditável

Todo vídeo completo da série deve terminar, depois do desfecho, com uma cena bem curta do rosto do personagem principal daquele episódio e o narrador dizendo **“Inacreditável!”**. Usar o personagem e as correções visuais já adotados no vídeo; não fixar o piloto do voo 5390 como personagem de todas as histórias. A voz é a do narrador, não uma fala histórica atribuída à pessoa retratada.

Buscar cerca de dois segundos, ajustando à fala e deixando um pequeno respiro final. Manter o rosto legível, a palavra da legenda fora dos olhos e o mesmo acabamento do episódio. Um retrato novo com aproximação suave pode atender ao pedido; não acrescentar animação complexa, falas extras ou movimento de boca por padrão.

Quando o pedido for só adicionar esse encerramento a um vídeo pronto, produzir apenas o trecho novo e juntar os dois arquivos. Preservar a parte existente sem recalcular as cenas e, quando os formatos permitirem, sem recomprimir suas imagens. Conferir duração, passagem de som, rosto e legenda na junção, além da abertura do arquivo final. A skill `narracao-videos-elevenlabs` fornece a fala reaproveitável e suas referências.

## Capa básica a partir do próprio vídeo

Em toda entrega de vídeo completo, incluir também uma thumbnail (imagem de capa) básica, feita com um quadro do próprio vídeo e uma chamada curta. Em pedidos apenas de roteiro, planejamento, áudio ou ajuste isolado, não iniciar essa etapa automaticamente. Uma instrução específica do usuário sobre a capa prevalece.

Referência enviada pelo usuário em 2 de novembro de 2026: [capa do episódio de Mawson](assets/thumbnail-mawson-referencia.png). Inspirar-se na composição, sem repetir o tema ou o nome de Mawson em outros episódios. Para a série Inacreditável, usar como direção:

- Escolher uma imagem expressiva e nítida do próprio episódio, com protagonista ou acontecimento principal reconhecível. Preservar o estilo do vídeo, seja desenho plano ou cena tridimensional; não gerar uma ilustração nova para substituir o quadro.
- Usar letras grandes, grossas e de alto contraste, com chamada curta em poucas linhas. Na referência, o topo traz o selo amarelo “INACREDITÁVEL!”, a chamada principal combina branco e amarelo sobre uma faixa escura, e a caixa amarela inferior identifica a história ou o protagonista. Adaptar a quantidade e a posição dos elementos ao quadro, sem cobrir rosto ou ação essencial.
- Usar texto fiel à história, sem inventar acontecimentos ou exagerar fatos para atrair cliques. A chamada da capa é diferente da legenda da narração; evitar parágrafos e informações pequenas demais para o celular.
- Aproveitar o quadro limpo da montagem, antes das legendas, quando disponível, mantendo a mesma cena e o mesmo instante do vídeo. Se a legenda já estiver gravada na imagem, escolher outro instante ou reenquadrar sem perder a ação. Não deixar textos antigos aparecendo por baixo de faixas semitransparentes: a referência tem esse problema e ele não deve ser reproduzido.
- Manter a proporção do vídeo por padrão; para os episódios verticais, usar 9:16. Aplicar apenas os recortes, ajustes de contraste e faixas necessários à leitura. Preservar margens para não cortar palavras nos limites da imagem.
- Extrair e compor a capa com ferramentas locais já disponíveis, sem contratar geração adicional de imagem. Entregar a imagem final em PNG ou JPEG junto do vídeo e registrar o instante escolhido e o texto aplicado para permitir alterações.
- Abrir a capa exportada e conferir leitura em tamanho de celular, acentos, contraste, cortes e ausência de sobreposição com legendas antigas. A capa complementa o vídeo; não acrescentá-la como uma cena do arquivo de vídeo sem pedido do usuário.

