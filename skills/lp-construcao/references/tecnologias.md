# Opções de tecnologia

Estas são recomendações de uso, não limites absolutos dos produtos. Conferir a documentação oficial atual antes da implementação.

## Astro — padrão

Recomendar para páginas orientadas a conteúdo, apresentação e campanhas. Permite limitar o código enviado ao navegador e acrescentar partes interativas apenas onde necessário. Pode usar React e outras bibliotecas suportadas; não é preciso migrar toda a página para incorporar uma peça pronta.

Fontes: [Visão geral](https://docs.astro.build/en/concepts/why-astro/), [integração com React](https://docs.astro.build/en/guides/integrations-guide/react/).

## React + Vite — alternativa centrada em interação

Considerar quando a experiência depende principalmente de estado e interação no navegador, como simuladores ou configuradores, ou quando o projeto já usa essas ferramentas. Vite oferece estrutura de desenvolvimento e preparação dos arquivos; não resolve sozinho processamento no servidor. Para conteúdo que precisa chegar pronto aos visitantes e mecanismos de busca, avaliar como será entregue antes de escolher uma aplicação montada inteiramente no navegador.

Fontes: [Vite](https://vite.dev/guide/), [React](https://react.dev/learn).

## Next.js — alternativa integrada a aplicação

Considerar quando a página pertence a uma aplicação React com necessidades de processamento no servidor e estrutura compartilhada, ou quando o projeto existente já o utiliza. Não introduzir essa estrutura somente para uma página simples, um formulário ou uma animação.

Fonte: [Next.js](https://nextjs.org/docs).

## Regra de escolha

Oferecer as três opções com explicações breves. Astro é a recomendação inicial para uma página nova comum; necessidades reais e contexto existente podem mudar a recomendação. Perguntar se a decisão não estiver aprovada ou delegada. A escolha visual não determina a tecnologia. Desempenho depende da implementação e deve ser medido, sem garantias baseadas apenas no nome da ferramenta.

## Componentes e bibliotecas

Considerar [21st.dev](https://21st.dev/) e outras fontes conforme o projeto. Conferir disponibilidade, código, condições de uso e dependências no momento do uso. Um exemplo visual não garante compatibilidade nem concede automaticamente licença de reutilização. Não instalar bibliotecas específicas como requisito universal das três opções.
