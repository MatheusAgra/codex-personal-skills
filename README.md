# Minhas skills do Codex

Oito skills pessoais e instruções permanentes de colaboração. Estes arquivos precisam ser instalados em cada computador. Entrar na mesma conta não substitui esta instalação local.

## Instalar no notebook

É necessário ter Git, Python 3.9 ou posterior e acesso à conta MatheusAgra no GitHub. Como o repositório é privado, autentique-se antes pelo GitHub CLI ou pelo gerenciador de credenciais do Git.

```sh
git clone https://github.com/MatheusAgra/codex-personal-skills.git
cd codex-personal-skills
python install.py
```

No Windows, se o comando `python` não estiver disponível, use `py install.py`. Em macOS/Linux, normalmente use `python3 install.py`.

Depois, abra uma nova conversa no Codex. Peça: “Quais são minhas regras de comunicação e quais skills pessoais você tem disponíveis?”.

O instalador copia as oito skills para `~/.agents/skills`, local de instalação pessoal documentado pelo Codex, e integra as regras a `~/.codex/AGENTS.md`. Respeita `CODEX_HOME` quando definido. Para versões que usam a pasta antiga, indique explicitamente `--skills-dir` com o caminho da pasta `.codex/skills` desse computador. Não instale as mesmas skills nas duas pastas.

As instruções existentes são preservadas. Arquivos modificados ganham cópias de segurança dentro de `~/.codex/backups/codex-personal-skills`. O instalador atualiza somente estas oito skills. Se houver um `AGENTS.override.md` ativo, ele para antes de gravar: esse arquivo tem prioridade, e as regras precisam ser integradas nele.

## Skills incluídas

| Skill | Quando usar |
|---|---|
| comunicacao-clara | Sempre: palavras simples e explicações de termos técnicos entre parênteses |
| revisao-guiada-codigo | Revisões: problema real, cenário, consequência e correção |
| entender-alteracao | Explicações de mudanças: antes, depois, motivo e verificação |
| decisao-tecnica-acompanhada | Comparar opções relevantes e validar escolhas |
| investigacao-erros | Investigar falhas com evidências antes de corrigir |
| aprender-com-projeto | Aprender conceitos com exemplos do próprio código |
| ideia-em-tarefa | Esclarecer uma ideia e definir condições de conclusão |
| retomar-trabalho | Consolidar contexto e retomar pendências |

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
