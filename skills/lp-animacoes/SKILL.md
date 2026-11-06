---
name: lp-animacoes
description: "Planejar e implementar animações atraentes em landing pages, alinhadas à direção aprovada e ao uso no celular. Escolher movimentos, sequências e efeitos de rolagem, incluindo GSAP quando adequado; conferir leitura, movimento reduzido e custo de execução."
---

# Animações que apoiam a página

Aplicar `comunicacao-clara` e consultar `landing-pages` para memória, quando a central estiver configurada. Ler a direção aprovada e a etapa atual. Pedido de planejamento não inicia implementação; implementação autorizada não exige reabrir escolhas já confirmadas.

## Definir o movimento

Nas páginas novas, planejar movimento desde a direção visual, conforme [o método criativo aprovado](../landing-pages/references/metodo-criativo.md). O usuário quer animações variadas e próprias do conteúdo, não apenas o mesmo efeito de entrada aplicado a todas as seções. Camadas, transformação de cenas, escolha de conteúdo e percursos são possibilidades; a combinação deve pertencer ao conceito e funcionar no celular.

Relacionar cada efeito a uma função: destacar a promessa, demonstrar produto, explicar uma sequência ou responder à ação do visitante. Propor um momento de maior expressão e movimentos de apoio quando isso servir à composição; não impor o mesmo efeito a todas as seções. A quantidade e a intensidade dependem do estilo escolhido.

Registrar no plano: elemento, função, início, duração ou distância, intensidade, comportamento no celular, versão com movimento reduzido, versão sem efeito e critério de aceitação. Validar decisões visuais ou de tecnologia relevantes ainda não aprovadas ou delegadas. Ter instalado um módulo não aprova sua estética nem obriga instalar sua biblioteca em cada página.

Em entradas de palavras, conferir se o usuário já consegue perceber o texto quando o efeito começa. Usar o próprio texto como referência quando o espaço da seção antecipar o disparo; conferir também o limite do final da página. Tratar ponto de início e duração separadamente: um pedido para atrasar o começo não autoriza alongar o efeito. A linha de 75% usada no caso aprovado é um exemplo, não um valor obrigatório para todos os trechos.

## Escolher a implementação

- Para respostas breves de controles, considerar CSS ou recursos nativos antes de adicionar uma biblioteca. Respeitar a tecnologia e bibliotecas existentes.
- Para movimentos coordenados com GSAP, ler [gsap-core](../gsap-core/SKILL.md) e [gsap-timeline](../gsap-timeline/SKILL.md). Para movimentos ligados à rolagem, acrescentar [gsap-scrolltrigger](../gsap-scrolltrigger/SKILL.md).
- Ler [gsap-performance](../gsap-performance/SKILL.md) quando GSAP for usado. Em React, acrescentar [gsap-react](../gsap-react/SKILL.md). Não carregar módulos de outras tecnologias por hábito.
- Antes de usar os exemplos externos, ler [as ressalvas da revisão](references/erratas-gsap.md). Conferir a documentação oficial atual para o recurso concreto; não tratar exemplo como código pronto testado nem preservar erros só por serem de fonte oficial.
- Não migrar uma página para React ou Next.js somente por uma animação. Em Astro ou código nativo, inicializar depois de os elementos existirem; se houver navegação que troca páginas sem recarregar o navegador, criar e desfazer movimentos por página conforme a documentação atual da ferramenta.

## Limites de experiência e execução

Manter oferta, conteúdo essencial e ação principal acessíveis sem esperar uma sequência. Não esconder conteúdo permanentemente antes de confirmar a inicialização do movimento. Versão com movimento reduzido deve conservar a informação em ordem de leitura, evitando deslocamentos e rolagem forçada.

Movimentos de profundidade, rolagem horizontal e seções presas na tela são possibilidades específicas, não requisitos. Preservar rolagem natural e oferecer fluxo simples no celular e por teclado. Não depender de passar o mouse para revelar informação indispensável. Não substituir o cursor nem retirar o foco visível como decoração automática.

Preferir deslocamento, escala e transparência quando produzirem o efeito desejado; limitar grandes áreas de desfoque e camadas em movimento. Não prometer fluidez sem medição. Desfazer movimentos e eventos ao sair da página; limitar seletores ao componente e evitar apagar movimentos de outros componentes com uma limpeza global.

## Conferir e registrar

Passar pela página real em computador e celular: abertura, meio e final; toque, teclado, redimensionamento, retorno à página e movimento reduzido. Conferir que nenhum texto ou botão fica preso ou invisível se o efeito não iniciar. Medir o custo quando possível, registrando as condições e os limites reais.

Devolver ao plano e a `lp-verificacao` os efeitos feitos, arquivos, cenários conferidos e pendências. Registrar correções pertinentes na central com alcance explícito. Não inventar melhora de conversão por causa de movimento nem usar páginas antigas do usuário como referência.
