# Receitas técnicas adaptáveis

Exemplos novos, escritos para esta skill. Não dependem do código, das fontes, do mascote ou das bibliotecas do larperCord. Cada exemplo resolve um mecanismo; não é um modelo visual a copiar inteiro. Adaptar nomes, valores e integração ao projeto.

## 1. Superfície com estados e camada decorativa

CSS (linguagem de estilos) pode concentrar identidade em variáveis e atributos. Os valores abaixo são ilustrativos, não a paleta padrão da skill.

```css
:root {
  --surface: #faf6ef;
  --ink: #252921;
  --accent: #315745;
  --on-accent: #fff;
  --edge: #8c9487;
  --focus: #71400c;
  --radius: .35rem;
  --ease-settle: cubic-bezier(.2, .8, .2, 1);
}
html[data-mode="dark"] {
  color-scheme: dark;
  --surface: #18201b;
  --ink: #f1f5ee;
  --accent: #b5d6ad;
  --on-accent: #172217;
  --edge: #7a8d7c;
  --focus: #ffd7a3;
}
.action {
  position: relative;
  isolation: isolate;
  color: var(--on-accent);
  background: var(--accent);
  border: 1px solid transparent;
  border-radius: var(--radius);
  padding: .75rem 1.1rem;
  font: inherit;
  cursor: pointer;
  transition: background-color 150ms, box-shadow 150ms;
}
.action::after {
  content: "";
  position: absolute;
  inset: 3px;
  border: 1px solid currentColor;
  border-radius: inherit;
  opacity: 0;
  pointer-events: none;
  transition: opacity 150ms;
}
.action:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 4px;
}
@media (hover: hover) and (pointer: fine) {
  .action:not(:disabled):hover::after { opacity: .5; }
}
.action:not(:disabled):active::after { opacity: .8; }
.action:disabled { opacity: .55; cursor: not-allowed; }
@media (prefers-reduced-motion: reduce) {
  .action, .action::after { transition: none; }
}
```

O conteúdo permanece num `<button>` ou link real. Para `aria-disabled="true"`, tratar também a execução da ação: o atributo sozinho não impede clique. Conferir contraste no contexto, não deduzi-lo dos nomes das variáveis.

## 2. Entrada progressiva sem conteúdo invisível por padrão

```css
[data-reveal] { opacity: 1; transform: none; }
[data-reveal].reveal-pending { opacity: 0; transform: translateY(18px); }
[data-reveal].reveal-ready {
  opacity: 1;
  transform: none;
  transition: opacity 420ms ease, transform 520ms cubic-bezier(.2,.8,.2,1);
}
@media (prefers-reduced-motion: reduce) {
  [data-reveal].reveal-pending { opacity: 1; transform: none; }
  [data-reveal].reveal-ready { transition: none; }
}
```

JavaScript (código de interação) ativa ocultação só depois de instalar observação. Ler a preferência também durante o uso.

```javascript
function installReveals(elements) {
  const nodes = Array.from(elements);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  if (reduced.matches || !('IntersectionObserver' in window)) return () => {};
  const show = node => {
    node.classList.remove('reveal-pending');
    node.classList.add('reveal-ready');
  };
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      show(entry.target);
      observer.unobserve(entry.target);
    }
  }, { rootMargin: '0px 0px -6% 0px' });
  const showAll = () => {
    observer.disconnect();
    nodes.forEach(show);
  };
  const onPreference = () => { if (reduced.matches) showAll(); };
  reduced.addEventListener('change', onPreference);
  try {
    for (const node of nodes) {
      observer.observe(node);
      node.classList.add('reveal-pending');
    }
  } catch (error) {
    showAll();
    reduced.removeEventListener('change', onPreference);
    throw error;
  }
  return () => {
    showAll();
    reduced.removeEventListener('change', onPreference);
  };
}
```

Ao montar e desmontar componentes, chamar a limpeza retornada. Evitar esse efeito em alertas, ações iniciais, resultados urgentes ou elementos já focados. Para grupos, definir atraso limitado conforme a sequência visível, sem esconder a ação principal.

## 3. Coordenadas e aproximação ao ponteiro

Funções puras que permitem testar a matemática sem navegador:

```javascript
function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}
function pointerUnit(clientX, clientY, rect) {
  return {
    x: clamp((clientX - rect.left) / Math.max(rect.width, 1), 0, 1),
    y: clamp((clientY - rect.top) / Math.max(rect.height, 1), 0, 1)
  };
}
function proximity(x, y, centerX, centerY, radius) {
  if (radius <= 0) return 0;
  return clamp(1 - Math.hypot(x - centerX, y - centerY) / radius, 0, 1);
}
function smoothingAlpha(deltaMs, timeConstantMs) {
  if (timeConstantMs <= 0) return 1;
  return 1 - Math.exp(-Math.max(deltaMs, 0) / timeConstantMs);
}
```

Para inclinar um cartão: `rotateY = (x - .5) * amplitude` e `rotateX = (.5 - y) * amplitude`. Para luz: `--pointer-x = x * 100%`, `--pointer-y = y * 100%`. Um gradiente radial usa essas coordenadas no centro; a intensidade vem de um valor do tema.

Para letras ou objetos próximos, `t = proximity(...)`; deslocamento `-t * amplitude`, escala `1 + t * ganho`. Medir centros quando a geometria mudar, não em toda atualização do ponteiro. Fontes carregadas, troca de tema, redimensionamento e mudanças de composição invalidam essas medidas.

Para uma perseguição suave, atualizar `current += (target - current) * smoothingAlpha(deltaMs, tau)`. Essa forma considera o tempo e evita depender de uma taxa específica de quadros. Parar o ciclo quando a distância ficar pequena; voltar a iniciá-lo só quando o alvo mudar. Não usar um ciclo perpétuo para esperar o mouse.

Medir o invólucro imóvel; escrever a transformação na camada visual interna. Agendar uma atualização por quadro com `requestAnimationFrame` (agenda trabalho antes do próximo desenho). No encerramento, cancelar o quadro e limpar propriedades temporárias. Proteger toque, preferência por menos movimento e aba oculta.

## 4. Comparador claro/escuro ou antes/depois

```css
.comparison { position: relative; }
.comparison img { display: block; inline-size: 100%; }
.comparison .after {
  position: absolute;
  inset: 0;
  block-size: 100%;
  object-fit: cover;
  clip-path: inset(0 calc(100% - var(--split, 50%)) 0 0);
}
```

As imagens precisam ter o mesmo tamanho e enquadramento. Uma camada é a referência principal; a outra deve ter descrição complementar sem repetir desnecessariamente a leitura. Separar o controle do recorte:

```javascript
function installComparison(range, scene) {
  const update = () => {
    const raw = Number(range.value);
    const value = Number.isFinite(raw) ? clamp(raw, 0, 100) : 50;
    scene.style.setProperty('--split', value + '%');
  };
  range.addEventListener('input', update);
  update();
  return () => range.removeEventListener('input', update);
}
```

Usar `<input type="range" min="0" max="100" value="50">` com rótulo e explicação do sentido dos extremos. A comparação continua operável com teclado e toque. Se adicionar movimento por ponteiro à prévia, fazê-lo opcional e não contrariar um ajuste explícito no controle.

## 5. Inversão geométrica para rearranjo

```javascript
function invertRect(before, after) {
  return {
    dx: before.left - after.left,
    dy: before.top - after.top,
    sx: before.width / Math.max(after.width, 1),
    sy: before.height / Math.max(after.height, 1)
  };
}
function inversionTransform(delta) {
  return `translate(${delta.dx}px, ${delta.dy}px) scale(${delta.sx}, ${delta.sy})`;
}
```

Com origem `0 0`, a transformação inicial representa o retângulo antigo sobre o novo. Animar até `transform: none`. Medir antes e depois no mesmo sistema de coordenadas; antecessores transformados podem exigir conversão. Não misturar coordenadas da tela com medidas internas de uma cena escalada.

Se a cena usar coordenadas internas, manter todos os retângulos nesse espaço e aplicar a escala só no invólucro. É o princípio usado na demonstração do larperCord. Separar perspectiva e profundidade do rearranjo com elementos aninhados.

A matemática não cuida de foco, elementos removidos, imagens que carregam depois ou cancelamento. Tratar esses casos na integração. Usar identidade estável por item. Em conteúdo real, preferir uma dissolução curta se a escala deformar letras de forma perceptível.

## 6. Escolha mais recente vence

A aplicação funcional é imediata; a apresentação pode animar. O mecanismo abaixo cancela a decoração anterior sem atrasar a nova escolha.

```javascript
function createLatestChange({ validate, commit, play }) {
  let active = null;
  return async function change(next) {
    validate(next);
    active?.abort();
    const controller = new AbortController();
    active = controller;
    commit(next);
    try {
      await play(next, controller.signal);
    } catch (error) {
      if (!controller.signal.aborted) throw error;
    } finally {
      if (active === controller) active = null;
    }
  };
}
```

Contrato: `validate` recusa valores desconhecidos; `commit` aplica de forma síncrona o estado, controles e preferência; `play` só cuida de decoração e respeita o sinal de cancelamento, inclusive na limpeza. Se não houver movimento, `play` conclui sem trabalho.

Para uma cena que precisa aplicar o estado no meio da transição, manter separadamente destino desejado e estado exibido, usar uma identificação de execução e verificar que ela continua atual antes de cada escrita. Ao cancelar ou reduzir movimento, concluir no último destino. Não adicionar isso a uma troca simples que não precise desse grau de coordenação.

## 7. Tema completo por atributos

```css
html[data-theme="preciso"] {
  --radius: 2px;
  --content-max: 76rem;
  --title-weight: 650;
  --section-gap: 4rem;
}
html[data-theme="editorial"] {
  --radius: 0px;
  --content-max: 69rem;
  --title-weight: 450;
  --section-gap: 6rem;
}
```

Esses nomes apenas ilustram duas gramáticas. O projeto define fontes, composição, materiais e modos completos. Atributos escolhem regras conhecidas; não recebem estilos arbitrários de entrada externa. Definir cada propriedade nas duas direções evita resíduos de uma troca anterior.

Tratar a configuração visual como estado compartilhado pequeno. Separar resolver preferência, aplicar, sincronizar controles e notificar cenas. Não é necessário um novo gerenciador de estado ou uma biblioteca de animação para isso.
