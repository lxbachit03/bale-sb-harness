# Academia (Scholarly Mobile) (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 79 (`academia-scholarly-mobile`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #58 (CSV row 79) · Mobile · status `supplemental` · era Timeless Scholarly · complexity High. Aliases: none. [UUPM]
- Keywords: academia, library, mahogany, parchment, brass, crimson, serif, drop cap, arch-top, vignette, leather, scholarly, tactile. [UUPM]
- Effects and motion: Deep mahogany backgrounds, oak surface cards, brass accented CTAs, arch-top hero/imagery, heavy vignette overlays, sepia-tinted images, drop caps with brass Cinzel, Roman numeral volume headings, slow timing-based animations (Easing.out poly(4)), zero neon or modern tech cues. [UUPM]
- Best for: Knowledge management apps, deep reading tools, ritual-heavy personal brands, lore-heavy RPG/roleplay apps, culture-specific community platforms. [UUPM]
- Not for: Hyper-modern tech dashboards, neon/glassmorphism, playful Gen Z branding. [UUPM]
- Variant of [Editorial Grid / Magazine](editorial-grid-magazine.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #1C1714; --color-surface: #241F1C; --color-ink: #E8DFD4; --color-muted: #8B837C;
  --color-rule: #38322E; --color-edge: #706962;
  --color-accent: #C9A962; --color-link: #C9A962; --color-focus: #C9A962;
  --color-primary: #C9A962; --color-on-primary: #0B0B0B;
  --font-display: "Playfair Display", Georgia, serif; --font-body: "Noto Serif", Georgia, serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 4px; --radius-control: 4px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `editorial`.
- Source colours [UUPM]: primary Mahogany #1C1714, Oak #251E19; secondary Parchment #E8DFD4, Worn Leather #3D332B, Faded Ink #9C8B7A, Brass #C9A962, Library Crimson #8B2635.
- Source variables [UUPM]: `--bg: #1C1714, --bg-alt: #251E19, --fg: #E8DFD4, --muted: #3D332B, --muted-fg: #9C8B7A, --border: #4A3F35, --accent-brass: #C9A962, --accent-crimson: #8B2635, --radius: 4px, --arch-radius: 100px, --shadow-card: 0 4px 6px rgba(0,0,0,0.4), --font-heading: Cormorant Garamond, --font-body: Crimson Pro, --font-label: Cinzel`.
- Fonts [DERIVED]: Noto Serif, Playfair Display, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode conditional, preferred mode dark; this token block is the dark one. [UUPM]
- Mobile conditional; performance `cost:moderate|drivers:animation,blur`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
- Frameworks: react-native, expo; conversion ◐ Medium. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 13.48:1; ink on surface 12.38:1; muted on paper 4.77:1; link on paper 7.90:1; primary label on primary 8.75:1; focus ring on paper 7.90:1; control edge on paper 3.29:1. `--color-accent` on paper is 7.90:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Mahogany/oak/parchment palette applied,
- [UUPM] Brass used on all tappable items,
- [UUPM] Arch-top imagery used in hero/cards,
- [UUPM] Drop caps & Roman numerals used,
- [UUPM] Vignette overlay present,
- [UUPM] No sans-serif body fonts,
- [UUPM] No neon/bright modern colors,
- [UUPM] Animations use non-spring timing,
- [UUPM] Inputs use worn-leather style,
- [UUPM] Wax seal badges implemented
- [UUPM] Avoid it for: Hyper-modern tech dashboards, neon/glassmorphism, playful Gen Z branding.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Academia (Scholarly Mobile) mobile interface using academia, library, mahogany, parchment, brass, crimson, serif, drop cap. Prioritize clear hierarchy, safe areas, touch targets, visible focus, and reduced-motion alternatives.
- [UUPM] CSS: backgroundColor: '#1C1714', altSurface: '#251E19', textColor: '#E8DFD4', mutedBg: '#3D332B', borderColor: '#4A3F35', brass: '#C9A962', crimson: '#8B2635', borderRadius: 4 (default), archTopRadius: 100 for hero, shadowOpacity:0.4 shadowRadius:6 elevation:8 for cards, textShadow on headings, vignette overlay via LinearGradient

## Choose when / avoid when
- Choose: Knowledge management apps, deep reading tools, ritual-heavy personal brands, lore-heavy RPG/roleplay apps, culture-specific community platforms.
- Avoid: Hyper-modern tech dashboards, neon/glassmorphism, playful Gen Z branding.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="max-width:390px;margin:auto;min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Good morning</h1><p class="lead">Three things are due today.</p><div class="surface" style="padding:var(--space-md);display:grid;gap:var(--space-xs)"><b>Next task</b><span class="tag">Today</span></div><input class="field" placeholder="Add a task" aria-label="Add a task"><button class="btn btn--primary">Start</button><button class="btn btn--ghost">Later</button></main>
```
