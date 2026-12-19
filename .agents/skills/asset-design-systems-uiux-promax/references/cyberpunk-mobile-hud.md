# Cyberpunk Mobile HUD (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 80 (`cyberpunk-mobile-hud`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #59 (CSV row 80) · Mobile · status `supplemental` · era Cyber-Noir · complexity High. Aliases: none. [UUPM]
- Keywords: cyberpunk, neon, glitch, chamfered, orbitron, jetbrains, scanlines, crt, hud, matrix, military, decker. [UUPM]
- Effects and motion: Deep void background with neon radiance, chamfered 45° corners via SVG/Skia, scanline overlay, CRT flicker opacity oscillation, glitch animations (translateX ±2), neon pulses around buttons, HUD corner brackets, terminal prompt text inputs, heavy use of blurView holographic panels. [UUPM]
- Best for: Gaming dashboards, crypto/cyberpunk apps, sci-fi companion tools, hacker OS skins, data-heavy monitoring HUDs. [UUPM]
- Not for: Serious enterprise, health/finance requiring calm trust, minimal editorial apps. [UUPM]
- Variant of [HUD / Sci-Fi FUI](hud-sci-fi-fui.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #0A0A0F; --color-surface: #121217; --color-ink: #E0E0E0; --color-muted: #7C7C7F;
  --color-rule: #26262A; --color-edge: #606063;
  --color-accent: #00FF88; --color-link: #00FF88; --color-focus: #00FF88;
  --color-primary: #00FF88; --color-on-primary: #0B0B0B;
  --font-display: "JetBrains Mono", ui-monospace, monospace; --font-body: "JetBrains Mono", ui-monospace, monospace; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: 0;
  --radius-card: 0px; --radius-control: 0px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `glow`; type family: `terminal`.
- Source colours [UUPM]: primary Void #0A0A0F, Card #12121A; secondary Neon Green #00FF88, Neon Magenta #FF00FF, Cyber Cyan #00D4FF, Neutral Text #E0E0E0, Alert Red #FF3366, Border #2A2A3A.
- Source variables [UUPM]: `--bg: #0A0A0F, --card: #12121A, --fg: #E0E0E0, --muted: #1C1C2E, --accent: #00FF88, --accent2: #FF00FF, --accent3: #00D4FF, --border: #2A2A3A, --destructive: #FF3366, --radius: 0px, --font-heading: Orbitron, --font-body: JetBrains Mono`.
- Fonts [DERIVED]: JetBrains Mono, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">`.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode not-recommended, dark mode supported, preferred mode dark; this token block is the dark one. [UUPM]
- Mobile native; performance `cost:high|drivers:animation,large-images`; accessibility `risk:conditional|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `caveats`. [UUPM]
- Frameworks: react-native, custom, expo; conversion ✓ High. [UUPM]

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
.surface { background: var(--color-surface); border: 1px solid color-mix(in oklab, var(--color-accent) 45%, transparent); border-radius: var(--radius-card); box-shadow: 0 0 0 1px color-mix(in oklab, var(--color-accent) 20%, transparent), 0 0 24px -6px color-mix(in oklab, var(--color-accent) 55%, transparent); }
.glow { text-shadow: 0 0 12px color-mix(in oklab, var(--color-accent) 70%, transparent); }
```

The recipes are [DERIVED]: one control, surface, field and tag set per effect family, built only from the tokens above.

## Guardrails
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 14.96:1; ink on surface 14.15:1; muted on paper 4.75:1; link on paper 14.73:1; primary label on primary 14.68:1; focus ring on paper 14.73:1; control edge on paper 3.15:1. `--color-accent` on paper is 14.73:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Chamfered corners used instead of radius,
- [UUPM] Scanline & CRT flicker implemented,
- [UUPM] Orbitron + JetBrains Mono typography,
- [UUPM] Neon glow shadows on primary buttons,
- [UUPM] Glitch animation on active states,
- [UUPM] Prompt-style inputs with custom cursor,
- [UUPM] HUD corner brackets implemented,
- [UUPM] Safe-area system status bar styled,
- [UUPM] Reduced motion disables glitch/flicker,
- [UUPM] Icons configured with Lucide accent color
- [UUPM] Avoid it for: Serious enterprise, health/finance requiring calm trust, minimal editorial apps.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a Cyberpunk Mobile HUD mobile interface using cyberpunk, neon, glitch, chamfered, orbitron, jetbrains, scanlines, crt. Prioritize clear hierarchy, safe areas, touch targets, visible focus, and reduced-motion alternatives.
- [UUPM] CSS: backgroundColor: '#0A0A0F', cardBg: '#12121A', accent: '#00FF88', accent2: '#FF00FF', accent3: '#00D4FF', borderColor: '#2A2A3A', destructive: '#FF3366', borderRadius: 0, chamfer via SVG path, shadowColor accent with animated radius, scanline overlay View pointerEvents='none', withRepeat glitch translateX [-2,2,0], Easing.steps(2)

## Choose when / avoid when
- Choose: Gaming dashboards, crypto/cyberpunk apps, sci-fi companion tools, hacker OS skins, data-heavy monitoring HUDs.
- Avoid: Serious enterprise, health/finance requiring calm trust, minimal editorial apps.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="max-width:390px;margin:auto;min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Good morning</h1><p class="lead">Three things are due today.</p><div class="surface" style="padding:var(--space-md);display:grid;gap:var(--space-xs)"><b>Next task</b><span class="tag">Today</span></div><input class="field" placeholder="Add a task" aria-label="Add a task"><button class="btn btn--primary">Start</button><button class="btn btn--ghost">Later</button></main>
```
