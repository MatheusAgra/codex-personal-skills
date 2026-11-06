# Revisão do piloto com Remotion

Em 3 de novembro de 2026, o usuário pediu explicitamente:

- Usar Remotion para aprimorar o vídeo explicativo de dois minutos sobre a internet.
- Escolher fontes diferentes das da primeira versão.
- Substituir a paleta inicial azul, considerada sem vida, por uma aparência mais estilosa.
- Trocar a voz para Kaique.
- Usar três telas como inspiração: branco quadriculado com letras muito pesadas e destaques turquesa; fundo turquesa com cartões inclinados; preto quadriculado com brilho turquesa e textos em camadas.

A revisão implementou Outfit nos títulos, DM Sans nos textos de apoio, turquesa, verde-água, branco, preto esverdeado e laranja pontual. Usou cartões com perspectiva, sombras, brilho localizado, palavras destacadas e movimentos com aceleração e acomodação. Essa implementação foi entregue para avaliação; não presumir que cada detalhe já foi aprovado como preferência permanente.

A voz Kaique foi gerada com o identificador `Hmn4B9B77pf6ttydteJ8`, modelo `eleven_v4`, estabilidade 0,5 e similaridade 0,75, sem valor explícito de exagero de estilo. Essa troca foi pedida para o piloto; não substituir automaticamente os perfis de outras séries.

## Cuidados específicos do Remotion

- Calcular as animações a partir do quadro atual, sem relógio de navegador nem animações CSS dependentes de tempo real.
- Carregar as fontes locais e aguardar sua disponibilidade antes de produzir os quadros. Incluir licenças e arquivos de fontes no projeto quando a licença permitir.
- Conferir também as mudanças internas das cenas, não apenas uma imagem por bloco: no piloto, a abertura muda de composição, o oceano vira um detalhe da fibra e o encerramento muda de quatro cartões para uma frase grande.
- Inspecionar títulos grandes junto dos elementos em perspectiva; estes podem ocupar espaço fora da caixa original. Na revisão, os blocos de dados foram reposicionados para não cobrir o título.
- Reutilizar uma sessão do navegador na conferência de vários quadros, fechando-a ao concluir. Abrir uma sessão nova para cada imagem causou uma falha de recursos neste ambiente.
- Usar os novos tempos quando trocar a voz. Não reaproveitar a sincronização da voz anterior por coincidência de roteiro.
- Entregar um projeto Remotion real, com cenas editáveis e fontes incluídas, e não apenas um projeto que reproduz o arquivo final antigo.

Documentação oficial: [animação por molas](https://www.remotion.dev/docs/spring), [produção do arquivo](https://www.remotion.dev/docs/renderer/render-media) e [fontes](https://www.remotion.dev/docs/fonts-api).
