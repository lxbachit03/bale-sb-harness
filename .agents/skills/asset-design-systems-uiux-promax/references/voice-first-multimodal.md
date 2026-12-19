# Voice-First Multimodal (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 63 (`voice-first-multimodal`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #40 (CSV row 63) · General · status `active` · era 2025+ Voice Era · complexity Medium. Aliases: none. [UUPM]
- Keywords: Voice UI, multimodal, audio feedback, conversational, hands-free, ambient, contextual, speech recognition. [UUPM]
- Effects and motion: Voice waveform visualization, listening pulse, processing spinner, speak animation, smooth transitions. [UUPM]
- Best for: Voice assistants, accessibility apps, hands-free tools, smart home, automotive UI, cooking apps. [UUPM]
- Not for: Visual-heavy content, data entry, complex forms, noisy environments. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FAFAFA; --color-surface: #EDEDED; --color-ink: #141414; --color-muted: #6A6A6A;
  --color-rule: #D0D0D0; --color-edge: #888888;
  --color-accent: #9B8FBB; --color-link: #776B95; --color-focus: #9589B5;
  --color-primary: #9B8FBB; --color-on-primary: #0B0B0B;
  --font-display: "Lexend", system-ui, sans-serif; --font-body: "Lexend", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `access`.
- Source colours [UUPM]: primary Calm neutrals: Soft White #FAFAFA, Muted Blue #6B8FAF, Gentle Purple #9B8FBB; secondary Audio waveform colors, status indicators (listening/processing/speaking), success/error tones.
- Source variables [UUPM]: `--listening-color: #6B8FAF, --speaking-color: #22C55E, --waveform-height: 60px, --pulse-duration: 1.5s, --indicator-size: 24px, --voice-accent: #9B8FBB`.
- Fonts [DERIVED]: Lexend, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
- Frameworks: web-speech-api, react; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.65:1; ink on surface 15.74:1; muted on paper 5.18:1; link on paper 4.66:1; primary label on primary 6.60:1; focus ring on paper 3.08:1; control edge on paper 3.40:1. `--color-accent` on paper is 2.86:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Voice recognition works,
- [UUPM] Visual feedback clear,
- [UUPM] Listening state obvious,
- [UUPM] Speaking animation smooth,
- [UUPM] Fallback UI provided,
- [UUPM] Accessibility excellent
- [UUPM] Avoid it for: Visual-heavy content, data entry, complex forms, noisy environments.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a voice-first multimodal interface. Use: voice waveform visualization, listening state indicator, speaking animation, minimal visible UI, audio feedback cues, hands-free optimized, conversational flow, ambient design.
- [UUPM] CSS: Web Speech API integration, canvas for waveform, animation: pulse for listening, status indicators (color change), audio visualization (Web Audio API), minimal chrome, large touch targets

## Choose when / avoid when
- Choose: Voice assistants, accessibility apps, hands-free tools, smart home, automotive UI, cooking apps.
- Avoid: Visual-heavy content, data entry, complex forms, noisy environments.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">Voice-First Multimodal</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
