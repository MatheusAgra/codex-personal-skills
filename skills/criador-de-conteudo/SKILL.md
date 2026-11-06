---
name: criador-de-conteudo
description: Consultar e manter a central pessoal de produção de conteúdo, recuperando preferências e registrando correções entre vídeos. Usar ao criar, editar, revisar ou retomar vídeos e publicações do usuário; executar apenas a etapa solicitada.
---

# Continuidade da criação de conteúdo

Localizar a central antes de orientar a produção. Na cópia local, ela é a pasta ancestral que contém `AGENTS.md`, `config/skills.json` e `memoria/preferencias.md`. Na cópia global, ler `references/central-local.json` para o caminho desta máquina. Se o caminho não existir, procurar o projeto explicitamente indicado pelo usuário; não criar uma segunda memória silenciosamente.

Ler o `AGENTS.md` da central, as preferências e a continuidade. Recuperar o registro da produção e os retornos pertinentes. Reutilizar escolhas já feitas, perguntando apenas sobre lacunas relevantes. Usar a skill própria da etapa; esta entrada não substitui roteiro, narração ou animação.

Quando o usuário pedir correção, registrar data, origem, alcance, pedido, regra e forma de conferir pelo programa `scripts/registrar_feedback.py` da central. Proposta do assistente fica como proposta; correção particular não vira preferência universal. Não copiar conversas inteiras, credenciais ou dados sem relação com a produção.

Ao terminar ou pausar trabalho relevante, atualizar o registro da produção, o resumo da sessão e a continuidade. Se houver mudança reutilizável de método, ajustar a skill específica e conferir suas cópias local e global com `scripts/sincronizar_skills.py`. Preservar alterações concorrentes e não apagar arquivos para resolver divergência.

O usuário autorizou manter os registros de criação de conteúdo; isso não autoriza consumo pago, publicação ou ações externas novas. Não iniciar etapas de mídia fora do pedido atual. Não alegar que guardar memória treina automaticamente o modelo ou comprova melhora.
