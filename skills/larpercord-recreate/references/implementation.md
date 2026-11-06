# Mapa de implementação

Ler esta referência ao editar ou migrar o site. Para restaurar sem alterações, usar os utilitários.

## Arquivos principais

Todos os caminhos desta seção são relativos a `assets/upstream/`, ou à pasta do projeto restaurado.

| Arquivo ou pasta | Responsabilidade |
|---|---|
| `docs/` | Resultado pronto para servir. Inclui todos os recursos visuais, não só a página inicial. |
| `site/landing.html` | Página inicial bilíngue. Marcadores `{{inglês||português}}` são resolvidos pelo gerador. |
| `site/guide/en/` e `site/guide/pt/` | Fontes dos guias em texto com marcação. |
| `themes/*.kdl` | 11 descrições originais de cores, opções e disposição do aplicativo. |
| `themes/README.md` e `README.pt-BR.md` | Fontes para o guia de escrita de temas. |
| `docs/plugins.md` e `plugins.pt-BR.md` | Fontes para o guia de extensões em Lua. |
| `docs/lsp.md` e `lsp.pt-BR.md` | Fontes para o guia de comunicação com editores. |
| `tools/gen_site.py` | Gera páginas, mapa do site, índice de busca, dados e ícone animado. Só precisa de Python 3. |
| `src/core/version.zig` | Fonte de `v0.6.0` usada pelo gerador. Não é necessário compilar Zig. |
| `.github/workflows/pages.yml` | Evidência do fluxo original de publicação. Não é executado pelos utilitários. |

A cópia preserva arquivos de apoio dentro de `docs/`, incluindo imagens PNG antigas e exemplos de extensões. Mesmo quando não aparecem na abertura, não apagar por suposição.

## Arquivos entregues ao navegador

| Arquivo em `docs/assets/site/` | Responsabilidade |
|---|---|
| `site.css` | Todos os estilos e animações; 837 linhas na revisão coletada. Há redefinições posteriores. |
| `data.js` | Define `window.LC_DATA`: ordem e valores exatos dos temas. Gerado. |
| `boot.js` | Define `window.LC_apply` e aplica preferências antes da exibição. |
| `site.js` | Troca de tema, busca, rolagem, mascote, galeria, imagens, efeitos e adaptação da fluidez. |
| `playground.js` | Lê a linguagem KDL (formato de texto que descreve o tema), destaca texto e desenha uma versão simplificada do aplicativo. |
| `presets.js` | Define `window.LC_PRESETS`, carregado quando o editor entra em cena. Gerado. |
| `layouts.js` | Define `window.LC_LAYOUTS`, usado na demonstração de partes móveis. Gerado. |
| `morph.js` | Reposiciona os painéis da abertura, separa em camadas e reage a mudanças de tema. |
| `search-en.js`, `search-pt.js` | Define `window.LC_SEARCH` conforme o idioma, ao abrir a busca. Gerado. |

Na cabeça da página: estilos, depois `data.js`, depois `boot.js`. A abertura carrega `playground.js`, `layouts.js`, `morph.js` com execução adiada e termina com `site.js` após a barra inferior. Preservar a ordem e as condições de carga. Não transformar todos os arquivos em módulos sem adaptar as variáveis compartilhadas.

Eventos próprios: `lc-theme` informa mudança do tema; `lc-rendered` informa atualização dos textos e imagens; `lc-cycle` informa avanço automático da demonstração. A preferência `larper` deve continuar selecionada durante o ciclo.

As páginas declaram `data-root`, `data-lang`, `data-page` em `<html>`. `data-root` vale vazio na raiz inglesa, `../` na abertura portuguesa e no guia inglês, `../../` no guia português. O idioma lógico é `pt`, embora o idioma do documento seja `pt-BR`. Não montar caminhos assumindo sempre a raiz do domínio.

## Medidas e famílias de letras

Valores iniciais em `site.css`: corpo de 14,5 px com altura de linha 1,75; largura central de conteúdo de 1120 px e margem mínima de 20 px; abertura com referência de 1320 px. Barra inferior de 26 px; cabeçalho com espaçamento de 28 px e altura definida pelo conteúdo. Títulos e distâncias usam limites mínimo e máximo conforme a largura da tela. Consultar os seletores finais, não apenas a primeira definição.

O tema altera `data-display`, `data-fx`, `data-mode` e variáveis de cores em `<html>`. Departure Mono é decisiva para os títulos pixelados. Archivo varia peso e largura; Fraunces varia peso, forma e itálico. Os nomes de arquivos exatos estão em `catalog.json`.

## Imagens e demonstrações

- `docs/assets/shots/en/` e `pt/`: imagens reais de 1280 × 800 em WebP e vídeo de login por idioma. Usar a imagem correspondente ao idioma.
- Imagem escura: `{tema}.webp`; clara: `{tema}-claro.webp`. Exceção: `larper` claro aponta para `classico-claro.webp`.
- `docs/assets/icon-live.svg`: ícone gerado. Há outros ícones, logotipos, imagem de compartilhamento e imagem de doação.
- O mascote animado também está incorporado às páginas como desenho vetorial; substituir por um único arquivo de imagem elimina partes da animação.
- A demonstração da abertura usa painéis reais do documento com perspectiva e posição calculadas a partir de `LC_LAYOUTS`. O editor usa uma árvore própria de elementos de exemplo. As imagens reais embaixo são um terceiro recurso. Não substituir esses três papéis por uma única captura.

## Hospedagem e independência

O utilitário `serve_site.py` reproduz o prefixo `/larperCord/` e entrega a página 404 com código 404. Também permite acessar os arquivos sem prefixo para conferência local. É uma visualização local, não um serviço para publicação.

Para hospedar sob outro prefixo, revisar `BASE_URL` e a geração de 404 em `tools/gen_site.py`, além dos endereços de divulgação. Servir os arquivos com os tipos corretos para `.woff2`, `.webp`, `.mp4`, `.js` e `.css`. Abrir `index.html` diretamente pelo explorador de arquivos não substitui um servidor local: área de transferência, rotas e carregamentos podem se comportar de outro modo.

A cópia funciona sem a rede para o site e suas demonstrações. Visitar destinos externos e consultar a versão mais recente continua dependendo da rede. Nenhum utilitário precisa de senha, conta de Discord, GitHub ou acesso à máquina original.
