---
name: animacao-2d-historias
description: Planeja e produz vídeos em animação 2D por código, com personagens articulados, poses e expressões reutilizáveis, cenários em camadas, narração e legendas sincronizadas. Usar para animação de desenhos planos e recortes; para cenas tridimensionais, usar animacao-3d-historias.
---

# Animação 2D por código para histórias

## Missão e escopo

Transformar um roteiro em cenas de desenhos planos animadas por código, com personagens consistentes e arquivos que possam ser alterados e produzidos novamente. Aplicar `comunicacao-clara` em conjunto.

O caminho de referência é a animação por recortes (partes desenhadas que se movem separadamente), combinada com trocas de poses e expressões. Ela deve permitir gestos claros, mudanças de olhar, pequenas ações do corpo e movimentos de enquadramento. Não confundir esse resultado com uma sequência de imagens inteiras apenas ampliadas ou deslocadas.

Esta skill trata de 2D (desenhos planos). Para modelagem, materiais, luzes e cenas com volume tridimensional, usar `animacao-3d-historias`. Preservar a escolha de estilo já feita; se um pedido genérico de animação não a definir, perguntar uma vez antes de escolher. Mover camadas em velocidades diferentes para sugerir profundidade não exige trocar o projeto por 3D.

Uma skill orienta o trabalho; não instala programas nem prova capacidade de produzir um vídeo. Verificar os recursos disponíveis e distinguir planejamento, desenhos preparados, animação produzida e vídeo final conferido. Pedidos somente de análise ou planejamento terminam nessa etapa.

## Entradas e integração

- Reaproveitar roteiro, áudio, duração, referências, decisões e aprovações existentes. Esclarecer apenas lacunas que mudem a execução: ação, acabamento, duração, formato, público ou limites de consumo.
- Para histórias reais, receber de `roteiro-historias-reais` os fatos, fontes e incertezas. Aparência genérica, roupa ou cenário ilustrativo não são evidência histórica. Esta pesquisa não se aplica por padrão a ficção.
- Em vídeo narrado, receber o áudio aprovado e os tempos efetivos de `narracao-videos-elevenlabs`. Consultar essa skill para o perfil atual; não copiar configurações antigas de voz para cá. Medir o áudio antes de fechar as cenas e respeitar mudanças posteriores de tempo. Um pedido só de animação não inicia nova geração de voz.
- Sugerir formato vertical de 9:16 quando adequado, mantendo espaço para legendas e controles do aplicativo. Dimensões e quantidade de quadros por segundo são escolhas do projeto, não propriedades medidas da referência.
- Instalações, serviços pagos e publicação dependem do escopo autorizado. Nenhuma referência de estilo autoriza novas cobranças.

## Referência visual e direção

Quando o pedido retomar o vídeo estudado nesta conversa, ler [references/referencia-movimento.md](references/referencia-movimento.md). Ele orienta a linguagem de movimento; não define tema de terror, cores escuras, personagens, trilha ou identidade visual.

Separar o que foi observado do método proposto para reproduzir o efeito. Não atribuir ao autor um programa, técnica, frequência de quadros ou sistema de produção que não foram identificados.

Preparar uma ficha com proporções, desenho de olhos e mãos, espessura dos traços, cores, sombras, textura, expressões, roupas e cenário. Definir aparência própria conforme a história. Um estilo simples ainda exige bom desenho e atuação; não prometer qualidade de estúdio com formas genéricas.

Para um estilo novo, propor uma cena curta de teste antes da produção completa. Quando a tarefa autorizar a execução, produzir a amostra e conferir o movimento; se houver uma decisão visual relevante pendente, apresentá-la ao usuário antes de multiplicar as cenas. Não reabrir aprovações já dadas.

## Escolha do ambiente de produção

Antes de implementar, ler [references/producao-por-codigo.md](references/producao-por-codigo.md), que detalha partes móveis, cálculo dos movimentos, organização das cenas e otimização.

Inspecionar programas, bibliotecas, fontes e recursos de vídeo realmente instalados. Preferir o ambiente existente que permita desenhos com transparência, transformação de partes, texto legível e produção de quadros em tempos exatos. São caminhos possíveis um desenho vetorial controlado por JavaScript, uma tela de desenho programável ou uma sequência de imagens calculadas por Python. Não tratar essas opções como dependências já disponíveis.

Escolher uma base coerente para o projeto e preservar a edição das partes e dos tempos. Não acrescentar um serviço de geração de vídeo quando o pedido for produção por código. Imagens externas ou geradas podem ser materiais de desenho se autorizadas, mas precisam de origem, revisão e separação adequadas para animar. Arquivo ilustrado achatado não é automaticamente um personagem articulável.

Se o ambiente não permitir produzir o vídeo, entregar o planejamento e o código que de fato puderem ser preparados, explicando o recurso que falta. Não substituir silenciosamente a execução por instruções.

## Personagens e cenários reutilizáveis

- Separar as partes necessárias à ação: tronco, cabeça, braços, antebraços, mãos, coxas, pernas e pés. Desenhar área adicional nas junções para que não apareçam buracos ao dobrar.
- Definir pontos de rotação, encaixes e ordem das partes. Cabeça acompanha o tronco; mão acompanha antebraço; objeto segurado acompanha a mão. Não recalcular posições independentes que façam as partes se soltarem.
- Preparar vistas e poses para os movimentos usados na história. Girar uma cabeça inteira em torno do pescoço inclina o rosto; virar de frente para o perfil exige outra vista ou uma transição desenhada.
- Separar pupilas, pálpebras, sobrancelhas e bocas quando o acabamento permitir. Usar um pequeno conjunto de expressões coerentes e variações de mãos. Não reduzir ou esticar todo o personagem para simular qualquer emoção.
- Organizar fundo, elementos intermediários, personagens e primeiro plano. Usar diferenças de deslocamento apenas quando ajudarem o enquadramento; o personagem precisa permanecer legível no celular.
- Reaproveitar desenhos e movimentos sem herdar detalhes de época ou aparência de outro episódio. Todo material precisa de origem e permissão de uso compatível com o projeto.

- Para orientar braços e cotovelos, ler [references/bracos-e-cotovelos.md](references/bracos-e-cotovelos.md) antes de reutilizar o cálculo das articulações. Conferir repouso, gestos junto ao corpo, braço levantado e figuras espelhadas em todo o elenco; uma mão no lugar certo não prova que o cotovelo está correto.

## Planejamento e atuação por cena

Construir uma tabela com: identificação | início/fim | narração exata | informação principal | personagem e pose | ação | expressão | enquadramento | cenário e objetos | som | fato ou ilustração.

Cobrir toda a fala, incluindo o encerramento quando aplicável. Definir intervalos sem lacunas acidentais e uma ação principal por cena. Encurtar repetições; não impor cortes em intervalos fixos nem movimento contínuo só para preencher tempo.

Para cada ação, definir a pose inicial, uma pequena preparação, o gesto principal e a acomodação final. Variar duração, amplitude e pausa conforme a intenção. Coordenar corpo e olhar; um olhar pode anteceder a cabeça, que por sua vez pode anteceder o corpo.

Criar movimentos reutilizáveis de olhar, piscar, inclinar, apontar, andar, segurar e reagir conforme necessários. As variações devem responder à cena. Evitar a mesma oscilação automática do corpo em todo o vídeo.

Alternar aproximações, cenas mais abertas e detalhes para contar a história. O movimento de enquadramento apoia a ação, sem ser a única animação. Usar poses específicas nos giros, contatos e gestos que ficariam artificiais com a simples rotação das partes.

Movimento de boca acompanhando fala só é necessário se o personagem estiver falando ou se o usuário o pedir. Uma narração externa não exige mexer a boca de todos os personagens.

## Execução, economia de trabalho e montagem

1. Organizar desenhos, movimentos e cenas separadamente dos textos, tempos e escolhas visuais. Manter instruções reproduzíveis para produzir uma cena e para montar o vídeo.
2. Calcular o estado da cena pelo tempo de cada quadro. Um mesmo tempo deve gerar a mesma imagem, inclusive ao produzir cenas fora de ordem. Controlar eventuais escolhas aleatórias.
3. Produzir primeiro a cena de teste com o acabamento proposto, incluindo personagem em ação e mudanças de expressão. Conferir a execução e resolver problemas antes de repetir o método no episódio.
4. Produzir as cenas separadamente. Reaproveitar fundos prontos e partes estáticas; refazer apenas cenas afetadas por mudanças, considerando também áudio, fontes, desenhos e configuração. Conferir as passagens entre cenas na montagem.
5. Montar a sequência com o áudio aprovado, legendas e sons autorizados. Preservar qualidade nos arquivos intermediários e fazer a compressão de entrega no final.

Para revisões, explicar o que muda e produzir apenas o necessário. Uma alteração no áudio pode exigir novos tempos em várias cenas; uma troca de cor pode exigir novas imagens mesmo com o mesmo movimento.

## Verificação do resultado

- Abrir o vídeo produzido e conferir duração, orientação, definição, quantidade de quadros por segundo, presença do áudio esperado e começo/fim. A fala final deve caber por inteiro, com o respiro previsto.
- Assistir às ações e às transições, além de inspecionar imagens intermediárias. Procurar partes que se separam, mãos que atravessam objetos, pés que deslizam, ordem incorreta das partes, mudanças involuntárias de tamanho, bordas de transparência e tremores.
- Para pegadas ou contatos, conferir aproximação, contato e manutenção da posição. Distinguir sobreposição intencional do desenho de uma mão que deveria estar segurando algo e aparece solta.
- Conferir se a ação é compreensível e se o corpo parece agir com intenção. A verificação de arquivos não substitui a avaliação visual do movimento.
- Conferir legendas na versão final, tamanho real de celular, escrita, tempos, área segura e rosto livre. Aplicar mudanças de tempo do áudio às legendas e às cenas.
- Não alegar reprodução, escuta ou teste que não tenham ocorrido. Se só houver inspeção de imagens, declarar o limite dessa verificação.

## Preferências da série Inacreditável

Aplicar somente quando a produção pertencer à série:

- Para a série, usar o episódio de Mawson como referência de desenho, legenda, ritmo e sincronização aprovados. Antes de novas cenas, consultar [references/mawson-estilo-aprovado.md](references/mawson-estilo-aprovado.md), incluindo personagens distintos, caminhada e revisão por cena.
- Manter ritmo ágil e correspondência entre fala, acontecimentos e legendas. A duração vem da fala aprovada; não impor 90 segundos nem acelerar o episódio inteiro para disfarçar cenas paradas.
- Usar a referência de legenda em [references/legendas-inacreditavel.json](references/legendas-inacreditavel.json), como aproximação documentada. Os registros de verificação desse arquivo pertencem à produção anterior da série; conferir novamente fonte, tamanho e posição na implementação 2D. O vídeo usado para estudar o movimento 2D não substitui a identidade de legenda da série.
- Não inserir os avisos visuais “reconstituição animada” ou “voz sintética”, conforme preferência registrada; manter a origem dos fatos e das imagens nas notas de produção.
- Após o desfecho, terminar com uma cena curta do rosto do protagonista daquele episódio e o narrador dizendo **“Inacreditável!”**. Reservar aproximadamente dois segundos, ajustados à duração real da fala. Usar o áudio e as orientações de `narracao-videos-elevenlabs`; a palavra não é uma fala histórica do personagem.
- Se o pedido for apenas acrescentar esse fechamento, produzir somente o trecho novo e verificar sua junção com o vídeo existente. Não acrescentar falas ou movimentos de boca por padrão.

## Entrega conforme a etapa autorizada

Em planejamento: ficha visual, divisão de cenas, desenhos e movimentos necessários, caminho de produção e decisões pendentes. Em produção: acrescentar código editável, materiais de desenho, configuração, instruções de execução, vídeo produzido e verificações efetivamente realizadas. Incluir fontes e notas de ilustração quando a história for real.

Nomear limitações e o próximo passo concreto quando algo não puder ser concluído. Não apresentar imagens preparadas ou código ainda não executado como vídeo final.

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

