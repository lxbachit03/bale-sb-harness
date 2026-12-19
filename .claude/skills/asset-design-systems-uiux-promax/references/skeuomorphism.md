# Skeuomorphism (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 13 (`skeuomorphism`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #13 (CSV row 13) · General · status `active` · era 2007-2012 iOS · complexity High. Aliases: none. [UUPM]
- Keywords: Realistic, texture, depth, 3D appearance, real-world metaphors, shadows, gradients, tactile, detailed, material. [UUPM]
- Effects and motion: Realistic shadows (layers), depth (perspective), texture details (noise, grain), realistic animations (300-500ms). [UUPM]
- Best for: Legacy apps, gaming, immersive storytelling, premium products, luxury, realistic simulations, education. [UUPM]
- Not for: Modern enterprise, critical accessibility, low-performance, web (use Flat/Modern). [UUPM]

## Tokens

```css
:root {
  --color-paper: #F3E9DC; --color-surface: #E8DDD0; --color-ink: #2B1D12; --color-muted: #726559;
  --color-rule: #D0C4B8; --color-edge: #908276;
  --color-accent: #8B5A2B; --color-link: #8B5A2B; --color-focus: #8B5A2B;
  --color-primary: #8B5A2B; --color-on-primary: #FFFFFF;
  --font-display: system-ui, -apple-system, "Segoe UI", sans-serif; --font-body: system-ui, -apple-system, "Segoe UI", sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `skeuo`; type family: `apple`.
- Source colours [UUPM]: primary Rich realistic: wood, leather, metal colors, detailed gradients (8-12 stops), metallic effects; secondary Realistic lighting gradients, shadow variations (30-50% darker), texture overlays, material colors.
- Source variables [UUPM]: `--gradient-stops: 8-12, --texture-overlay: noise+grain, --shadow-layers: 3+, --animation-duration: 300-500ms, --depth-effect: pronounced, --tactile: true`.
- Fonts [DERIVED]: the platform's system face; no web font is linked.
- [DERIVED] the source row lists no hex colour; paper, ink and accent are chosen here from its colour words.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode conditional, dark mode conditional, preferred mode auto; this token block is the light one. [UUPM]
- Mobile not-recommended; performance `cost:high|drivers:animation,large-images`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: css-in-js, custom; conversion ◐ Medium. [UUPM]

## Component recipes

```css
h1, h2, h3 { font-weight: var(--display-weight); }
.stage { background: var(--color-paper); }
.btn { min-height: 48px; padding: 0 var(--space-lg); border: 1px solid transparent; border-radius: var(--radius-control); font-weight: 600; cursor: pointer; transition: transform var(--dur-micro) var(--ease-out), background-color var(--dur-short) var(--ease-out); }
.btn--primary { background: var(--color-primary); color: var(--color-on-primary); }
.btn--ghost { background: transparent; color: var(--color-ink); border-color: var(--color-edge); }
.btn:hover { transform: translateY(-1px); } .btn:active { transform: translateY(0); }
.btn:disabled { opacity: 0.55; cursor: not-allowed; }
.field { min-height: 48px; padding: 0 var(--space-md); border: 1px solid var(--color-edge); border-radius: var(--radius-control); background: var(--color-paper); color: var(--color-ink); }
.tag { display: inline-block; padding: 2px var(--space-xs); border: 1px solid var(--color-rule); border-radius: var(--radius-control); font-size: var(--text-sm); color: var(--color-muted); }
a { color: var(--color-link); }
.fig { font-family: var(--font-figures); font-variant-numeric: tabular-nums; }
.surface { background: linear-gradient(180deg, color-mix(in oklab, var(--color-surface) 92%, white), var(--color-surface)); border: 1px solid var(--color-rule); border-radius: var(--radius-card); box-shadow: inset 0 1px 0 color-mix(in oklab, white 60%, transparent), 0 1px 2px color-mix(in oklab, black 20%, transparent), 0 8px 18px -8px color-mix(in oklab, black 35%, transparent); }
.btn--primary { background: linear-gradient(180deg, color-mix(in oklab, var(--color-link) 82%, white), var(--color-link)); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 13.60:1; ink on surface 12.19:1; muted on paper 4.70:1; link on paper 4.87:1; primary label on primary 5.84:1; focus ring on paper 4.87:1; control edge on paper 3.10:1. `--color-accent` on paper is 4.87:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Realistic textures applied,
- [UUPM] Complex gradients 8-12 stops,
- [UUPM] Multi-layer shadows,
- [UUPM] Texture overlays present,
- [UUPM] Tactile animations smooth,
- [UUPM] Depth effect pronounced
- [UUPM] Avoid it for: Modern enterprise, critical accessibility, low-performance, web (use Flat/Modern).

## Prompt and CSS keywords
- [UUPM] Prompt: Design a realistic, textured interface with 3D depth, real-world metaphors (leather, wood, metal), complex gradients (8-12 stops), realistic shadows, grain/texture overlays, tactile press animations. Perfect for premium/luxury products.
- [UUPM] CSS: background: complex gradient (8-12 stops), box-shadow: realistic multi-layer, background-image: texture overlay (noise, grain), filter: drop-shadow, transform: scale on press (300-500ms)

## Choose when / avoid when
- Choose: Legacy apps, gaming, immersive storytelling, premium products, luxury, realistic simulations, education.
- Avoid: Modern enterprise, critical accessibility, low-performance, web (use Flat/Modern).

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html

<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Skeuomorphism</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
