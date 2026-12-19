# Kinetic Typography (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 48 (`kinetic-typography`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #28 (CSV row 48) · General · status `active` · era 2020s Modern · complexity High. Aliases: none. [UUPM]
- Keywords: Motion text, animated type, moving letters, dynamic, typing effect, morphing, scroll-triggered text. [UUPM]
- Effects and motion: @keyframes text animation, typing effect, background-clip: text, GSAP ScrollTrigger, split text. [UUPM]
- Best for: Hero sections, marketing sites, video platforms, storytelling, creative portfolios, landing pages. [UUPM]
- Not for: Long-form content, accessibility-critical, data interfaces, forms, elderly users. [UUPM]

## Tokens

```css
:root {
  --color-paper: #0E0E10; --color-surface: #171719; --color-ink: #F7F7F2; --color-muted: #8A8A89;
  --color-rule: #2C2C2E; --color-edge: #6B6B6B;
  --color-accent: #FF5A1F; --color-link: #FF5A1F; --color-focus: #FF5A1F;
  --color-primary: #FF5A1F; --color-on-primary: #0B0B0B;
  --font-display: "Archivo", system-ui, sans-serif; --font-body: "Archivo", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 800; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `brutal`.
- Source colours [UUPM]: primary Flexible - high contrast recommended, bold colors for emphasis, animation-friendly palette; secondary Accent colors for emphasis, transition colors, gradient text fills.
- Source variables [UUPM]: `--text-animation-duration: 1s, --letter-delay: 0.05s, --typing-speed: 100ms, --gradient-text: linear-gradient(90deg, #color1, #color2), --morph-duration: 0.5s`.
- Fonts [DERIVED]: Archivo, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">`.
- [DERIVED] the source row lists no hex colour; paper, ink and accent are chosen here from its colour words.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the dark one. [UUPM]
- Mobile adaptable; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:high|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `caveats`. [UUPM]
- Frameworks: gsap, framer-motion; conversion ✓ Very High. [UUPM]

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
.surface { background: var(--color-surface); border: var(--rule-hair) solid var(--color-rule); border-radius: var(--radius-card); box-shadow: var(--shadow-card); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.94:1; ink on surface 16.66:1; muted on paper 5.58:1; link on paper 6.18:1; primary label on primary 6.31:1; focus ring on paper 6.18:1; control edge on paper 3.62:1. `--color-accent` on paper is 6.18:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Text animations smooth,
- [UUPM] Prefers-reduced-motion respected,
- [UUPM] Fallback for no-JS,
- [UUPM] Mobile performance ok,
- [UUPM] Typing effect timed,
- [UUPM] Scroll triggers work
- [UUPM] Avoid it for: Long-form content, accessibility-critical, data interfaces, forms, elderly users.

## Prompt and CSS keywords
- [UUPM] Prompt: Design with kinetic typography. Use: animated text, scroll-triggered reveals, typing effects, letter-by-letter animations, morphing text, gradient text fills, oversized hero text, text as the main visual element.
- [UUPM] CSS: @keyframes for text animation, background-clip: text, GSAP SplitText, typing effect (steps()), transform on letters, scroll-triggered (Intersection Observer), variable fonts for morphing

## Choose when / avoid when
- Choose: Hero sections, marketing sites, video platforms, storytelling, creative portfolios, landing pages.
- Avoid: Long-form content, accessibility-critical, data interfaces, forms, elderly users.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Kinetic Typography</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
