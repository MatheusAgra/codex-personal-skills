# Roteiro de aceitação

Distinguir verificação dos arquivos de comparação visual. A primeira prova restauração exata; a segunda depende do estado e do navegador.

## Restauração

1. Restaurar em pasta nova com `scripts/restore_site.py` e executar `scripts/verify_site.py`. Esperado: 241 arquivos idênticos e 1.244 referências locais válidas.
2. Executar `python tools/gen_site.py` dentro do projeto e repetir a verificação. O resultado deve continuar idêntico.
3. Confirmar que copiar a skill para outro caminho não quebra a restauração. Não há caminhos da máquina original nos utilitários.
4. Conferir que um destino não vazio é recusado sem sobrescrever seu conteúdo.

`--links-only` pula a igualdade com os originais quando houver alterações intencionais. O verificador não testa endereços externos, identificadores de seção, caminhos construídos por JavaScript nem ações do navegador.

## Navegador

- Abrir `/larperCord/` e `/larperCord/pt/`: texto, navegação, mascote, demonstração, imagem real e rodapé.
- Abrir os 15 guias em cada idioma: `getting-started`, `account`, `features`, `shortcuts`, `settings`, `voice`, `themes`, `theme-gallery`, `plugins`, `lsp`, `architecture`, `performance`, `privacy`, `status`, `contributing`.
- Conferir os links anterior/próximo, sumário, troca de idioma na mesma página e página 404.
- Percorrer as 12 opções em modo escuro e claro. Conferir seleção, letras, cores, cantos, texturas, imagem e legenda. Depois, recarregar e navegar até um guia para confirmar persistência.
- `F2`, `Shift+F2`, `Ctrl/Cmd+K`, `Ctrl/Cmd+Shift+P`, setas, Enter e Esc; buscar termo com e sem acento, termo inexistente, seção e tema.
- Selecionar `larper` para observar o ciclo automático. Conferir pausa com ponteiro sobre a demonstração e aba oculta. Não exigir que o ciclo selecione o tema da página.
- No editor, escolher arquivo, alterar largura, trocar ordem, usar “break it” e “reset”. Inserir erro de sintaxe e conferir preservação da última versão válida. Distinguir erro de sintaxe de componente desconhecido.
- Galeria: divisão claro/escuro com ponteiro e aplicação do tema ao clicar.
- Recursos: imagem destacada na rolagem em tela grande e imagens junto ao texto no celular.
- Botões de copiar: texto exato e confirmação temporária, conforme permissões do navegador.
- Comparar nas larguras 1440, 1100, 900 e 390 px. Verificar menu, demonstração, editor, galeria, guia, tabelas e barra inferior; não deixar rolagem horizontal no documento.
- Conferir preferência do sistema por menos movimento e `?fx=lite`. Ausência de certas animações nesses modos é esperada.
- Conferir console e requisições: sem arquivos locais ausentes. Falha da consulta externa de versão não deve impedir a página.

## Comparação visual honesta

Comparar com o mesmo idioma, tema, modo, tamanho, escala e posição da rolagem. Esperar fontes, imagens e transições. O relógio, letras durante animação, ciclo de temas e ponteiro causam diferenças esperadas. O modo leve muda perspectiva e efeitos; não compará-lo como se fosse o modo completo.

As capturas incluídas documentam a cópia local. Para confirmar igualdade com o site publicado, abrir o endereço remoto quando acessível e comparar nessas mesmas condições. Relatar qualquer comparação que não tenha sido possível.
