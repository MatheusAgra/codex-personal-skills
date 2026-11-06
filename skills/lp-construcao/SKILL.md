---
name: lp-construcao
description: "Implementar landing pages a partir de estrutura, textos e direção visual aprovados. Oferecer Astro como padrão, React + Vite e Next.js como alternativas; avaliar bibliotecas e componentes prontos, inclusive 21st.dev. Não redefinir o estilo nem publicar sem autorização."
---

Antes desta etapa, consultar [landing-pages](../landing-pages/SKILL.md) para preferências e correções dos projetos novos, sem usar páginas anteriores ao marco de 2026-11-04 como referência. Respeitar a etapa solicitada e as decisões já aprovadas.


# Construção

Aplicar `comunicacao-clara`. Ler o plano, decisões aprovadas e instruções do projeto. Inspecionar o projeto existente antes de criar estrutura ou instalar dependências. Se a proposta ainda estiver aberta, usar [lp-estrutura-direcao](../lp-estrutura-direcao/SKILL.md); não preencher decisões centrais silenciosamente.

## Escolher tecnologia

Ler [references/tecnologias.md](references/tecnologias.md). Oferecer três opções em linguagem comum, com recomendação ligada às necessidades: Astro como padrão; React + Vite para experiências centradas em interação; Next.js quando a página integrar uma aplicação com necessidades correspondentes.

Validar a escolha se ainda não estiver aprovada ou delegada. Se o usuário delegou, escolher sem repetir a pergunta e registrar o motivo. Projeto existente deve ser preservado, salvo migração autorizada. Um formulário, uma animação ou uma peça pronta em React não justificam, isoladamente, abandonar Astro.

Consultar documentação oficial para instalação, compatibilidade e recursos atuais. Não gravar versões presumidas nem misturar instruções de versões diferentes. Usar integrações e ferramentas exigidas pelo ambiente para o destino escolhido; não publicar ou criar serviços externos apenas porque estão disponíveis.

## Avaliar recursos reutilizáveis

Considerar 21st.dev e outras fontes de componentes, bibliotecas e modelos quando ajudarem a realizar a direção aprovada. Pesquisar apenas o necessário, examinar o código acessível e registrar origem, condições de uso identificáveis, dependências, compatibilidade, comportamento no celular, acessibilidade e peso. Se não puder conferir a fonte, não fingir que o fez.

Adaptar as peças à página; não montar uma colagem de estilos conflitantes. Não instalar um pacote grande para um efeito pequeno quando uma solução simples atende. Bibliotecas de movimento, ícones e interface são permitidas quando agregam valor concreto. Não executar comandos remotos sem examinar sua finalidade e origem.

## Implementar

- Realizar o conceito e o movimento do plano, usando [lp-animacoes](../lp-animacoes/SKILL.md) e seus módulos condicionais. A criatividade precisa aparecer na composição e nas interações construídas; não substituir uma proposta expressiva por blocos genéricos com uma ampliação ou entrada igual em todos. Preservar as escolhas aprovadas e consultar [o método criativo](../landing-pages/references/metodo-criativo.md) quando necessário.
- Construir hierarquia e seções conforme o plano, com conteúdo real e elementos de página apropriados. Centralizar decisões visuais reutilizáveis em variáveis ou convenção equivalente do projeto.
- Garantir funcionamento em celular e computador, por toque e teclado. Preservar foco visível, nomes de controles, descrições de imagens e leitura com movimento reduzido.
- Adaptar as cenas ao celular e preservar espaços entre palavras ao mudar quebras de linha. Em escolhas animadas, tratar cliques rápidos, pausa e retorno sem deixar imagens sobrepostas ou controles indisponíveis.
- Otimizar imagens conforme a tecnologia: dimensões adequadas, formatos compatíveis e carregamento coerente com a posição. Não atrasar por padrão a imagem principal visível na abertura.
- Manter texto importante editável e acessível. Não exigir animação para revelar a oferta ou liberar a ação principal.
- Implementar links e ações com destinos reais. Formulário precisa de destino de envio, validação e estados de sucesso/erro; se faltar integração, explicitar a pendência e não simular envio bem-sucedido. Evitar mensagens de teste a pessoas ou serviços reais sem autorização.
- Usar título, descrição e estrutura de títulos coerentes com a oferta. Não inventar domínio, endereço público, eventos de medição ou credenciais. Não incluir rastreamento ou serviços pagos fora do escopo.

Executar as verificações do projeto pertinentes às alterações. Iniciar a página para inspeção quando possível e passar a [lp-verificacao](../lp-verificacao/SKILL.md). Corrigir problemas observados sem ampliar o escopo. Uma compilação bem-sucedida não comprova o funcionamento completo.

## Entregar

Informar onde estão os arquivos, como executar ou abrir, tecnologia escolhida, materiais externos usados e pendências reais. Registrar o que foi efetivamente construído. Publicar somente no destino e escopo autorizados; se autorizado, concluir a publicação e verificar o endereço real.

Quando houver planejamento, execução ou conferência de movimento nesta etapa, ler [lp-animacoes](../lp-animacoes/SKILL.md) e aplicar somente a parte pertinente.
