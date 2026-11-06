# Ressalvas da revisão do material GSAP

Fonte preservada: `greensock/gsap-skills`, revisão `aed9cfd3277740755f6bfc1155c7aa645403b760`, consultada em 2026-11-04. Estas notas são análise do assistente, não preferências visuais do usuário. Conferir a [documentação oficial](https://gsap.com/docs/v3/Plugins/ScrollTrigger/) no momento de implementar.

- O exemplo horizontal de `gsap-scrolltrigger` contém `Max.max`, que não é função padrão de JavaScript, e usa `xPercent` com uma diferença medida em pixels. Não copiar esse trecho. Para deslocamento em pixels de conteúdo excedente, calcular o excesso real e usar `x` com valor negativo; se a intenção é acompanhar a rolagem, definir `scrub` explicitamente e invalidar medidas quando o tamanho mudar. Medir a largura correta do conteúdo, não presumir que todo conteúdo excedente cabe na largura do elemento.
- A orientação sobre `refreshPriority` nesse módulo diz que valores menores vêm primeiro. A documentação oficial indica que valores maiores são atualizados antes. Preferir criar movimentos na ordem da página; usar prioridade somente com necessidade e conferir os trechos presos após mudanças de tamanho.
- O exemplo de limpeza com `ScrollTrigger.getAll()` atua sobre a página inteira. Dentro de componente, desfazer somente os movimentos daquele componente por contexto ou referências próprias; não apagar efeitos de outras seções.
- `contextSafe` em `gsap-react` associa objetos criados em eventos ao contexto para que sejam desfeitos. Não presumir que cancela qualquer função depois da desmontagem; remover eventos e cancelar tarefas pendentes explicitamente.
- `will-change` não é requisito para todos os elementos animados. Usar somente quando houver benefício observado e liberar quando adequado; muitas camadas podem aumentar o consumo de memória.
- `gsap-plugins`, `gsap-utils` e exemplos externos à pasta das skills são referências opcionais não incluídas nesta instalação. Não afirmar que arquivos de exemplo estão disponíveis localmente.

Nenhum exemplo foi executado em uma landing page durante a organização da central. Validar o caso real antes de declarar o efeito pronto.
