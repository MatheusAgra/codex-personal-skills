---
name: frontend-visual-design
description: Create or refine the visual direction of frontend interfaces with a non-generic, polished aesthetic grounded in palette decisions, contrast, hierarchy, surface treatment, and intentional styling. Use when Codex is asked to design or restyle pages, components, landing pages, dashboards, marketing sections, or product UI where the user wants the result to feel refined, distinctive, premium, harmonious, or less generic.
---

# Frontend Visual Design

Design frontend UI with explicit art direction. Do not output generic SaaS layouts with arbitrary blues, default shadows, or unexamined spacing.

When the request is exploratory and the project does not already define a strong visual system, first establish a visual direction before writing UI code. If the project already has a design system, preserve it and use this skill only to improve polish and consistency without breaking the established language.

Read [references/color-and-style-direction.md](references/color-and-style-direction.md) when:
- the user asks for a polished, refined, premium, pleasing, harmonious, or distinctive visual result;
- the visual direction is under-specified;
- you need to justify palette, contrast, radius, border, or layering decisions.

## Workflow

### 1. Decide whether external research is warranted

Use external research conditionally, not mechanically.

Research before designing when:
- the user asks for a new visual direction from scratch;
- the task is brand-forward, marketing-heavy, or strongly aesthetic;
- the current UI has no coherent palette or styling logic;
- you are choosing a palette, mood, or art direction for a substantial interface.

Do not research when:
- the repo already has a clear design system or brand palette;
- the task is a narrow implementation detail inside an established UI;
- the user explicitly wants speed over exploration.

If research is useful, prefer authoritative or first-party sources about color systems, accessibility, and palette tooling. State what sources influenced the direction. If browsing is unavailable, say so and proceed from the local design context plus the principles in the reference file.

### 2. Define the visual direction before implementation

Before producing code for a new or substantially revised UI, define:
- the intended mood in 2-4 adjectives;
- the palette strategy:
  accent-led, neutral-led, warm editorial, muted premium, dark cinematic, etc.;
- the component feel:
  crisp, soft, dense, airy, editorial, technical, playful, formal;
- the structural styling:
  border radius, border strength, shadows, layering, texture, gradients, and motion restraint.

If the user request is ambiguous, make a clear proposal instead of drifting into default choices.

### 3. Build color as a system, not as isolated hex values

Always define colors by role before using them in code. At minimum, specify:
- background;
- surface;
- elevated surface;
- primary text;
- secondary text;
- accent;
- accent-contrast;
- border;
- muted/interstitial tone;
- success, warning, and error only if the interface needs them.

Do not scatter unrelated hex values across components. Prefer a small role-based set that can become tokens or CSS variables.

### 4. Enforce non-generic styling rules

Avoid these failure modes unless the existing product already uses them:
- default blue-on-white SaaS styling with no concept;
- oversized radius everywhere with no structural contrast;
- random gradients that do not support hierarchy;
- low-contrast muted text sold as "minimalism";
- one accent color used at full strength on every interactive element;
- flat surfaces with no layering logic;
- shadow-heavy cards used to compensate for weak layout.

Make deliberate tradeoffs:
- if the palette is restrained, use stronger type, spacing, or composition;
- if the accent is vivid, keep surfaces and neutrals controlled;
- if the UI is dense, use cleaner borders and tighter tonal steps;
- if the UI is soft, make depth legible through surface contrast, not blur alone.

### 5. Produce implementation-ready output

When generating or revising frontend code, include:
- palette tokens or CSS variables;
- concise notes on radius, border, shadow, and spacing logic when not obvious;
- a short rationale explaining why the direction is less generic and how it supports the product;
- accessibility-safe text/background combinations.

When useful, provide a brief "visual direction" block before the code.

## Output Expectations

For significant visual tasks, aim to provide this structure:

1. Direction
   A short statement of the aesthetic and intended user impression.
2. Palette
   Named roles with hex values.
3. UI Rules
   Radius, borders, depth, typography, spacing, and motion constraints.
4. Implementation
   The actual frontend changes.

Compress this when the task is small, but do not skip palette and structural intent.

## Guardrails

- Favor palettes that are harmonious and readable over palettes that merely look trendy.
- Prefer contrast that exceeds the minimum when the typography is thin, small, or low-weight.
- Use color sparingly for emphasis; let spacing, type scale, and layering carry hierarchy too.
- If asked to "make it prettier" without constraints, do not improvise a generic hero-plus-cards template. Propose a direction and then implement it.
- If the user asks for a comparison, present 2-3 visual directions with explicit criteria instead of pretending there is one obvious answer.
