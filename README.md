# Minhas skills do Codex

45 skills pessoais e instruções permanentes de colaboração. Estes arquivos precisam ser instalados em cada computador. Entrar na mesma conta não substitui esta instalação local.

## Instalar no notebook

É necessário ter Git, Python 3.9 ou posterior e acesso à conta MatheusAgra no GitHub. Como o repositório é privado, autentique-se antes pelo GitHub CLI ou pelo gerenciador de credenciais do Git.

```sh
git clone https://github.com/MatheusAgra/codex-personal-skills.git
cd codex-personal-skills
python install.py
```

No Windows, se o comando `python` não estiver disponível, use `py install.py`. Em macOS/Linux, normalmente use `python3 install.py`.

Depois, abra uma nova conversa no Codex. Peça: “Quais são minhas regras de comunicação e quais skills pessoais você tem disponíveis?”.

O instalador copia as 45 skills para `~/.agents/skills`, local de instalação pessoal documentado pelo Codex, e integra as regras a `~/.codex/AGENTS.md`. Respeita `CODEX_HOME` quando definido. Para versões que usam a pasta antiga, indique explicitamente `--skills-dir` com o caminho da pasta `.codex/skills` desse computador. Não instale as mesmas skills nas duas pastas.

As instruções existentes são preservadas. Arquivos modificados ganham cópias de segurança dentro de `~/.codex/backups/codex-personal-skills`. O instalador atualiza somente as skills presentes nesta coleção e seus arquivos auxiliares. Se houver um `AGENTS.override.md` ativo, ele para antes de gravar: esse arquivo tem prioridade, e as regras precisam ser integradas nele.

## Skills incluídas

- `animacao-2d-historias`
- `animacao-3d-historias`
- `animacao-videos-longos-minimalistas`
- `aprender-com-projeto`
- `comunicacao-clara`
- `criador-de-conteudo`
- `decisao-tecnica-acompanhada`
- `descricao-instagram-inacreditavel`
- `descricao-youtube-inacreditavel`
- `design-taste-frontend`
- `editar-videos-narrados`
- `entender-alteracao`
- `figma-create-design-system-rules`
- `figma-generate-design`
- `figma-implement-design`
- `frontend-visual-design`
- `gsap-core`
- `gsap-performance`
- `gsap-react`
- `gsap-scrolltrigger`
- `gsap-timeline`
- `ideia-em-tarefa`
- `investigacao-erros`
- `landing-pages`
- `larpercord-recreate`
- `lp-animacoes`
- `lp-construcao`
- `lp-discovery`
- `lp-estilo-acolhedor`
- `lp-estilo-comercial`
- `lp-estilo-criativo`
- `lp-estilo-elegante`
- `lp-estilo-industrial`
- `lp-estrutura-direcao`
- `lp-imagens`
- `lp-revisao-visual`
- `lp-vendas`
- `lp-verificacao`
- `narracao-videos-elevenlabs`
- `negociacao-consultiva`
- `retomar-trabalho`
- `revisao-guiada-codigo`
- `roteiro-historias-reais`
- `sites-autorais`
- `yt-ddiasmatt-animation`

As regras selecionam as skills conforme o pedido; não executam todas as rotinas em toda conversa. Elas orientam o comportamento, mas não garantem cumprimento perfeito nem substituem regras específicas do projeto.

## Atualizar outro computador

```sh
git pull --ff-only
python install.py
```

A atualização é manual. Editar arquivos instalados em um computador não atualiza este repositório automaticamente. Para distribuir uma mudança, atualize os arquivos correspondentes neste repositório, envie a alteração e repita os comandos acima nos outros computadores.

## Fontes oficiais

- [Como o Codex carrega skills](https://learn.chatgpt.com/docs/build-skills)
- [Instruções gerais e por projeto](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

## Consolidação em 2026-11-06

Incluídas as 44 skills pessoais instaladas e `sites-autorais`, proveniente de `my-skills`. As oito skills compartilhadas pelos repositórios foram comparadas e têm o mesmo texto. Skills do sistema e de extensões não fazem parte desta coleção.

A instalação inclui instruções, programas auxiliares, imagens, fontes e demais arquivos necessários. Nenhum programa das skills é executado durante a cópia. Créditos e licenças existentes foram preservados.

Os arquivos `references/central-local.json` das skills `landing-pages` e `criador-de-conteudo` guardam caminhos específicos de cada computador e ficam fora do repositório. Nessas duas skills, indique a central existente na nova máquina ou configure esse arquivo localmente. As centrais e suas memórias não estão incluídas nesta coleção.

Algumas skills dependem de programas ou conexões externas. Copiar a coleção não instala essas dependências, não contrata serviços e não configura credenciais.
