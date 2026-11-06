# Color And Style Direction

Use this reference when defining or defending frontend visual direction.

## Core principles

### 1. Choose palette harmonies intentionally

Use color harmony rules or image-derived extraction when the interface needs a fresh visual identity instead of arbitrary color picking.

Adobe Color documents two useful mechanisms:
- harmony rules on a color wheel;
- palette extraction from images plus selectable moods such as bright, dark, deep, and muted.

Practical implication:
- choose a base color with a reason;
- derive the rest of the palette from a harmony rule or a clear tonal strategy;
- if the UI should feel premium, restrained, or editorial, prefer controlled neutrals plus a selective accent instead of many saturated colors.

## 2. Treat color as roles and tokens

Carbon Design System emphasizes role-based tokens and themes instead of hard-coded hex values. Carry that idea into frontend work:
- define roles such as background, layer, text, border, link, support, and focus;
- let values change by theme or context while roles remain stable;
- use palette roles to create consistency across components.

Practical implication:
- start from roles;
- only then assign hex values;
- keep the number of distinct colors small.

## 3. Use layering to create refinement

Carbon's color guidance stresses layering logic and explicitly warns against casual use of midtones in light themes.

Practical implication:
- separate page background, card surface, and elevated surface with small tonal steps;
- avoid muddy middle grays when they weaken hierarchy;
- build depth with layered surfaces and borders before reaching for large shadows.

## 4. Contrast is a quality baseline, not an afterthought

W3C WCAG 2.1 Understanding 1.4.3 sets a minimum contrast ratio of 4.5:1 for normal text and 3:1 for large text. It also notes that thin or unusual fonts can effectively reduce readability even when nominal contrast passes.

Practical implication:
- target at least WCAG AA;
- exceed it when using fine type, muted palettes, or delicate weights;
- verify accent-on-surface and text-on-accent combinations, not just body text.

## 5. Client-facing polish comes from a system

A pleasing interface is not only a good palette. Refined visual work usually combines:
- a controlled neutral base;
- one clear accent family;
- consistent radius logic;
- visible but restrained borders;
- deliberate spacing and typography;
- depth created by surface contrast and hierarchy.

If the layout is visually weak, do not try to save it with stronger colors alone.

## Suggested decision heuristic

When starting from scratch:
1. Choose mood adjectives.
2. Decide whether the palette is neutral-led or accent-led.
3. Define color roles.
4. Define radius, border, shadow, and surface rules.
5. Check contrast.
6. Implement with tokens or CSS variables.

## Research notes

These references informed the skill:
- Adobe Color FAQ: harmony rules, image extraction, and trend galleries.
- Carbon Design System color overview: themes, tokens, layering, and restrained use of additional colors.
- W3C WCAG 2.1 Understanding 1.4.3: contrast thresholds and practical readability caveats.
