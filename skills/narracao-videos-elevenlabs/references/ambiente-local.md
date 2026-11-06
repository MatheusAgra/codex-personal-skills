> Atualização de 2 de novembro de 2026: o perfil atual desta série é Jarnathan/Eleven v4, descrito em `perfil-aprovado.json`. Os exemplos de vozes e modelos antigos abaixo são histórico do estúdio, não a seleção atual. O comando antigo `voz` não suporta automaticamente o caminho v4. A revisão de Harrison usou `/v1/text-to-dialogue/with-timestamps`, com `inputs`, `model_id: eleven_v4` e `settings` de estabilidade/similaridade; áudio e tempos vieram juntos. Consultar o esquema atual e reutilizar resultados antes de qualquer geração paga.

# Estúdio local já configurado

Pasta de referência: `C:\Users\mathe\Documents\Codex\2026-11-02\ins\outputs\estudio-animacao`. Conferir se ainda existe; ler `LEIA-ME.md`, `estudio.py`, `narracao.py` e `iniciar.ps1` antes de executar ou modificar. O caminho pertence ao projeto existente, não é exigência para vídeos futuros.

- Blender 4.5.9 portátil, Python `.venv` e FFmpeg já funcionam; não reinstalar sem necessidade demonstrada.
- O comando `voz` gera fala a partir de texto com reaproveitamento e tempos no mesmo pedido. Não executa a conversão Adam aprovada. Não colocar o modelo de conversão em `elevenlabs.json` como modelo de texto.
- A conexão ElevenLabs do Codex e a chave local são acessos separados. A autorização oficial configurou `.env`; não abrir nem imprimir seu conteúdo. O Python carrega a chave sem expô-la. O arquivo tem acesso restrito ao usuário e é ignorado pelo controle de versões.
- Existe alternativa cifrada em `.secrets/elevenlabs.dpapi`, carregada por `iniciar.ps1`. Não pedir segredo pelo chat nem instalar outra chave sem necessidade.
- `iniciar.ps1 elevenlabs-consultar` só consulta; não gera áudio nem altera cobrança. Consultar apenas dados pertinentes ao pedido.
- `montar` rejeita narração mais longa que o vídeo; preservar essa proteção.

Se uma tarefa pedir integrar a conversão ao código, usar a skill ElevenLabs `voice-changer` quando disponível e conferir documentação e permissões atuais. Não presumir que instalar estas instruções implementa a conversão no programa existente.
