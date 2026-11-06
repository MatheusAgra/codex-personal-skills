---
name: narracao-videos-elevenlabs
description: Prepara e produz narração de vídeos com o perfil Jarnathan/Eleven v4 aprovado, ritmo ágil, ajustes verificados e tempos para sincronizar cenas e legendas.
---

# Narração para os vídeos Inacreditável

Aplicar com `comunicacao-clara`. O padrão atual desta série é **Jarnathan — warm, confident, versatile**, identificador `c6SfcYrb2t09NHXiT80T`, modelo **`eleven_v4`**, geração direta do texto. Não confundir com Jarnathan Cross. Alterações explícitas posteriores do usuário prevalecem.

## Novas vozes preferidas

Em 2 de novembro de 2026, o usuário adicionou estas vozes às preferências de geração de áudio e narração do Inacreditável:

- **Will - Deep, Smooth and Affectionate** — identificador `CstacWqMhJQlnfLPxRG4`.
- **Kaique - Poetic, Soft and Gentle** — identificador `Hmn4B9B77pf6ttydteJ8`.

Tratar ambas como opções preferidas. O usuário não definiu prioridade entre elas nem pediu para substituir o perfil padrão Jarnathan. Quando a voz não estiver definida para uma nova produção, apresentar estas opções e confirmar a escolha antes de gerar. Ajustes aprovados pelo usuário para ambas: estabilidade **50%**, similaridade **75%** e **exagero de estilo no padrão do serviço, sem definir valor explícito**. Não converter padrão em zero nem acrescentar uma orientação de interpretação sem exagero. Consulta somente de leitura ao histórico em 2 de novembro de 2026, filtrada pelo identificador de cada voz, confirmou estabilidade 0.5 e similaridade 0.75 nos dois registros mais recentes de cada uma, com modelos `eleven_v4` e `eleven_v4_exp`; o campo de estilo não consta nas configurações registradas. Isso confirma a ausência de valor explícito no histórico, não um valor numérico padrão. Referências: Will `T1OOLQkAoPs6IXQQcyea` e `EULZJEkpjKBU2OWcn3Nn`; Kaique `p3r7kMCgIfUCzGkWYDBv` e `Tnxqgkz5kj1N6AhzwH7Q`. Aplicar estabilidade e similaridade nos campos aceitos pelo modelo escolhido, sem inventar parâmetros de estilo. Esses ajustes são próprios de Will e Kaique; preservar os ajustes existentes de Jarnathan. O registro destas preferências não autoriza geração paga por si só.

## Perfil aprovado e interpretação

Ler [references/perfil-aprovado.json](references/perfil-aprovado.json) para a configuração e a amostra que o usuário aprovou em 2 de novembro de 2026: estabilidade 30%, similaridade 80%, voz grave, ágil, expressiva e com personalidade. No v4, os campos são `stability` e `similarity`. Não transportar `similarity_boost`, `style`, `speed` ou reforço da voz de outro modelo sem verificar o esquema atual.

A amostra aprovada usou `[curious] [fast paced]` na pergunta e `[surprised] [fast paced]` em “Inacreditável!”. Essas instruções não devem ser lidas como narração. Evitar reticências e pausas longas em excesso. A intenção deve variar com a história; grave não significa arrastado. No v4 consultado, exagero e velocidade não têm controles numéricos equivalentes aos do Multilingual v2: orientar pela interpretação, sem inventar valores aceitos.

A amostra aprovada omitiu `language_code`. O código `pt-BR` foi recusado pelo serviço; não repeti-lo por parecer válido na descrição genérica. Preservar português brasileiro no texto e verificar códigos aceitos caso seja realmente necessário fixar um idioma.

O antigo perfil Adam era conversão de gravação, não geração direta, e foi substituído para esta série. Seu registro permanece em [references/perfil-adam-anterior.json](references/perfil-adam-anterior.json) somente para pedidos que explicitamente retomem esse método. Não reabrir aprovação de Jarnathan/v4 a cada vídeo já autorizado.

## Produção e sincronização

- Preferir a conexão ElevenLabs quando atender à configuração e aos tempos necessários. Se o acesso local oferecer áudio e tempos juntos, usar a rota documentada de diálogo com tempos, `POST /v1/text-to-dialogue/with-timestamps`, com `model_id: eleven_v4`, uma entrada com texto e voz e `settings` com estabilidade e similaridade. Confirmar o esquema atual; não enviar v4 ao antigo comando local `voz`, preparado para outro caminho.
- Manter o total do texto com instruções dentro do limite documentado da rota; a referência consultada recomenda até 2.000 caracteres por pedido. Quando áudio e tempos puderem vir juntos, evitar transcrição paga adicional.
- Antes do consumo, conferir texto, voz, modelo, ajustes e custo. O pedido atual do usuário autoriza as versões solicitadas; não pedir de novo a mesma autorização. Uma amostra significa uma versão por voz, salvo pedido diferente. Não contratar assinatura, publicar nem criar gastos recorrentes por inferência.
- Identificar o resultado por texto, voz, modelo, formato e ajustes. Guardar áudio, resposta original, tempos, consumo e configuração sem credenciais. Não repetir uma chamada com resultado incerto; conferir o histórico. Falha terminal e causa confirmada permitem corrigir o parâmetro dentro do pedido autorizado, com custo observado e sem tentativas cegas.
- Medir a duração real. A versão anterior com Adam foi considerada lenta; não usar 90 segundos como obrigação nem esticar cenas para preencher esse tempo. Ajustar cenas e legendas à nova fala.
- Se a leitura longa vier mais lenta que a amostra aprovada, primeiro conferir pausas. Um ajuste local moderado de tempo que preserve a altura da voz pode ser usado quando o usuário pediu mais velocidade; registrar o fator e transformar todos os tempos pela mesma regra. Não aplicar aceleração oculta nem alterar o tom grave.
- Preservar a fala limpa, sem ruído de ventilador ou ambiente acrescentado. Não acrescentar isolamento ou geração extra por padrão. Conferir integridade, duração, cobertura das palavras e ausência de corte final. A avaliação de pronúncia, interpretação e ruído continua sendo auditiva; não alegar escuta própria sem capacidade real.

## Ligação entre etapas

Para histórias reais, receber de `roteiro-historias-reais` o texto aprovado e as incertezas. Em vídeo completo, entregar à skill de animação correspondente à escolha do usuário (`animacao-2d-historias` para desenhos planos por código ou `animacao-3d-historias` para cenas tridimensionais por código) a voz aprovada, a duração medida, os tempos efetivos e o texto. Reutilizar a escolha já feita; se faltar, esclarecer antes da produção visual. A sincronização entre fala, cenas e legendas da primeira versão foi aprovada e deve ser preservada ao mudar voz, ritmo ou fonte. Pedido só de áudio não inicia animação.

Para aproveitar o ambiente existente, ler [references/ambiente-local.md](references/ambiente-local.md). Nunca copiar a chave da conexão para código ou mensagens. O acesso local carrega sua própria credencial protegida, sem exibi-la.

## Encerramento padrão da série Inacreditável

Por pedido explícito do usuário, todo vídeo completo da série deve terminar com o narrador dizendo **“Inacreditável!”**, em um trecho curto, normalmente perto de dois segundos. Manter a voz e o perfil aprovados; interpretar como uma reação breve de espanto e conclusão, sem arrastar a palavra.

Usar uma fala gerada especificamente para o encerramento. O recorte da abertura do voo 5390 foi rejeitado pelo usuário; não voltar a reutilizar esse recorte. A nova referência dedicada está em [assets/inacreditavel-jarnathan-encerramento.wav](assets/inacreditavel-jarnathan-encerramento.wav), com origem e ajustes em [references/encerramento-padrao.json](references/encerramento-padrao.json). Conferir o perfil antes de reutilizar a referência. Um pedido explícito de nova geração deve produzir uma fala nova, mesmo que exista um áudio anterior.

Entregar à animação o áudio curto e sua duração, preservando pequena margem antes e depois da palavra. Em novas produções, reservar o encerramento na duração total. Registrar esse padrão não autoriza consumo pago fora do pedido de produção vigente.
