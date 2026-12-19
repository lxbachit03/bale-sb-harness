# Minimalist Monochrome (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 70 (`minimalist-monochrome`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #50 (CSV row 70) · Mobile · status `supplemental` · era 2020s Editorial Mobile · complexity Medium. Aliases: none. [UUPM]
- Keywords: monochrome, black white, editorial, austere, typographic, sharp, zero radius, high contrast, brutalist, pocket editorial, serif, mechanical. [UUPM]
- Effects and motion: Instant inversion active state (tap → bg-black text-white, zero transition-none), no shadows (strictly 2D), full-bleed horizontal rules (4px black section dividers), subtle paper noise texture (opacity: 0.03), slide-in page transitions with hard edge. [UUPM]
- Best for: Luxury fashion e-commerce mobile, editorial publications, high-end portfolio apps, experimental/avant-garde brands, digital exhibitions. [UUPM]
- Not for: Entertainment, colorful brands, friendly consumer apps, anything requiring visual warmth or gradient. [UUPM]
- Variant of [Minimalism & Swiss Style](minimalism-and-swiss-style.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #EEEEEE; --color-ink: #000000; --color-muted: #4D4D4D;
  --color-rule: #CACACA; --color-edge: #717171;
  --color-accent: #000000; --color-link: #000000; --color-focus: #000000;
  --color-primary: #000000; --color-on-primary: #FFFFFF;
  --font-display: "Playfair Display", Georgia, serif; --font-body: "Noto Serif", Georgia, serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: none;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `flat`; type family: `editorial`.
- Source colours [UUPM]: primary Pure Black #000000, Pure White #FFFFFF; secondary Muted #F5F5F5, Dark Gray #525252, Border Light #E5E5E5.
- Source variables [UUPM]: `--color-bg: #FFFFFF, --color-fg: #000000, --color-muted: #F5F5F5, --color-muted-fg: #525252, --color-border: #000000, --color-border-light: #E5E5E5, --radius: 0px, --shadow: none, --border-hairline: 1px solid #E5E5E5, --border-thin: 1px solid #000000, --border-thick: 2px solid #000000, --border-heavy: 4px solid #000000, --font-display: Playfair Display, --font-body: Source Serif 4, --font-mono: JetBrains Mono`.
- Fonts [DERIVED]: Noto Serif, Playfair Display, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode conditional, preferred mode auto; this token block is the light one. [UUPM]
- Mobile native; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: react-native, expo, swiftui, tailwind; conversion ◐ Medium. [UUPM]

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
.surface { background: var(--color-surface); border-radius: var(--radius-card); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 21.00:1; ink on surface 18.10:1; muted on paper 8.45:1; link on paper 21.00:1; primary label on primary 21.00:1; focus ring on paper 21.00:1; control edge on paper 4.88:1. `--color-accent` on paper is 21.00:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] 0px border-radius on ALL elements,
- [UUPM] No shadows anywhere,
- [UUPM] Instant inversion on every tap (transition-none),
- [UUPM] 4px black line separates hero from content,
- [UUPM] Safe area respected (pt-safe pb-safe),
- [UUPM] h-14 touch targets,
- [UUPM] Sticky section headers with border-b,
- [UUPM] Typography hero: word spans full screen width,
- [UUPM] Paper noise texture on backgrounds,
- [UUPM] Menu word-label instead of icon
- [UUPM] Avoid it for: Entertainment, colorful brands, friendly consumer apps, anything requiring visual warmth or gradient.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Minimalist Monochrome mobile interface using monochrome, black white, editorial, austere, typographic, sharp, zero radius, high contrast. Prioritize clear hierarchy, safe areas, touch targets, visible focus, and reduced-motion alternatives.
- [UUPM] CSS: border-radius: 0px (ALL elements including modals), box-shadow: none, active:bg-black active:text-white transition-none, border-b-4 border-black (section dividers), divide-y divide-black (lists), font-family: Playfair Display (headers) + Source Serif 4 (body) + JetBrains Mono (labels), background-image: noise SVG opacity-[0.03]

## Choose when / avoid when
- Choose: Luxury fashion e-commerce mobile, editorial publications, high-end portfolio apps, experimental/avant-garde brands, digital exhibitions.
- Avoid: Entertainment, colorful brands, friendly consumer apps, anything requiring visual warmth or gradient.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="max-width:390px;margin:auto;min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Good morning</h1><p class="lead">Three things are due today.</p><div class="surface" style="padding:var(--space-md);display:grid;gap:var(--space-xs)"><b>Next task</b><span class="tag">Today</span></div><input class="field" placeholder="Add a task" aria-label="Add a task"><button class="btn btn--primary">Start</button><button class="btn btn--ghost">Later</button></main>
```
