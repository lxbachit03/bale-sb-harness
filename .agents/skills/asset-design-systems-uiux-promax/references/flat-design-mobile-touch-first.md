# Flat Design Mobile (Touch-First) (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 75 (`flat-design-mobile-touch-first`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #55 (CSV row 75) · Mobile · status `supplemental` · era 2010s–2020s Flat Mobile · complexity Low. Aliases: none. [UUPM]
- Keywords: flat, 2D, no shadow, color blocking, geometric, bold, poster, icon, touch-first, minimal, clean, tailored, cross-platform. [UUPM]
- Effects and motion: Immediate press feedback (scale 0.97, no delay), color section blocking (full-width contrasting View), zero elevation/shadow, solid icon containers (colored squares/circles), geometric low-opacity shape overlays, bottom tabs solid fill (no floating). [UUPM]
- Best for: Cross-platform apps (iOS+Android parity), information-dense dashboards, system UI, brand illustration, onboarding flows, marketing pages, icon design. [UUPM]
- Not for: Ultra-premium contexts needing depth/shadow, dark-mode-first products, contexts where flat design reads as unfinished or sterile. [UUPM]
- Variant of [Flat Design](flat-design.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #F1F2F3; --color-ink: #111827; --color-muted: #6A6F7A;
  --color-rule: #D4D5D9; --color-edge: #898E97;
  --color-accent: #3B82F6; --color-link: #2B72E5; --color-focus: #3B82F6;
  --color-primary: #3B82F6; --color-on-primary: #0B0B0B;
  --font-display: "Inter", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 6px; --radius-control: 6px; --rule-hair: 1px;
  --shadow-card: none;
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `flat`; type family: `swiss`.
- Source colours [UUPM]: primary Blue #3B82F6, Emerald #10B981; secondary Background #FFFFFF, Surface #F3F4F6, Text #111827, Amber #F59E0B, Border #E5E7EB.
- Source variables [UUPM]: `--bg: #FFFFFF, --surface: #F3F4F6, --fg: #111827, --primary: #3B82F6, --secondary: #10B981, --accent: #F59E0B, --border: #E5E7EB, --radius-sm: 6px, --radius-md: 12px, --radius-pill: 999px, --shadow: none, --elevation: 0, --touch-target: 48px, --spacing: 4 8 16 24 32 48`.
- Fonts [DERIVED]: Inter, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode conditional, preferred mode auto; this token block is the light one. [UUPM]
- Mobile native; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `full`. [UUPM]
- Frameworks: react-native, expo, nativewind, flutter, swiftui; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.74:1; ink on surface 15.83:1; muted on paper 5.04:1; link on paper 4.52:1; primary label on primary 5.35:1; focus ring on paper 3.68:1; control edge on paper 3.29:1. `--color-accent` on paper is 3.68:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Zero elevation AND shadowOpacity on all elements,
- [UUPM] Color-blocking sections (not borders),
- [UUPM] All touch targets ≥ 48×48,
- [UUPM] No gradients on flat elements,
- [UUPM] Icons inside solid colored containers,
- [UUPM] Pressable scale feedback,
- [UUPM] Geometric shapes as bg decoration,
- [UUPM] Bold flat bottom tabs (no floating),
- [UUPM] Primary headlines much larger than body,
- [UUPM] 4pt spacing system throughout
- [UUPM] Avoid it for: Ultra-premium contexts needing depth/shadow, dark-mode-first products, contexts where flat design reads as unfinished or sterile.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Flat Design Mobile (Touch-First) mobile interface using flat, 2D, no shadow, color blocking, geometric, bold, poster, icon. Prioritize clear hierarchy, safe areas, touch targets, visible focus, and reduced-motion alternatives.
- [UUPM] CSS: shadowOpacity: 0, elevation: 0, borderRadius: 6/12/999, height: 48 minimum touch targets, spacing: 4/8/16/24/32/48 system, backgroundColor (section blocking), Pressable scale: pressed ? 0.97 : 1, fontWeight: '800' heads / '600' sub / '400' body, letterSpacing: -0.5 heads / 1 labels, textTransform: 'uppercase' labels, strokeWidth={2.5} icons, borderWidth: 3/4 for featured CTAs

## Choose when / avoid when
- Choose: Cross-platform apps (iOS+Android parity), information-dense dashboards, system UI, brand illustration, onboarding flows, marketing pages, icon design.
- Avoid: Ultra-premium contexts needing depth/shadow, dark-mode-first products, contexts where flat design reads as unfinished or sterile.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="max-width:390px;margin:auto;min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Good morning</h1><p class="lead">Three things are due today.</p><div class="surface" style="padding:var(--space-md);display:grid;gap:var(--space-xs)"><b>Next task</b><span class="tag">Today</span></div><input class="field" placeholder="Add a task" aria-label="Add a task"><button class="btn btn--primary">Start</button><button class="btn btn--ghost">Later</button></main>
```
