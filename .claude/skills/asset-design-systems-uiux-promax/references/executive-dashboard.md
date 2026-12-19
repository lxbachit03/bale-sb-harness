# Executive Dashboard (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 30 (`executive-dashboard`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #67 (CSV row 30) · BI/Analytics · status `supplemental` · era 2020s Modern · complexity Medium. Aliases: none. [UUPM]
- Keywords: High-level KPIs, large key metrics, minimal detail, summary view, trend indicators, at-a-glance insights, executive summary. [UUPM]
- Effects and motion: KPI value animations (count-up), trend arrow direction animations, metric card hover lift, alert pulse effect. [UUPM]
- Best for: C-suite dashboards, business summary reports, decision-maker dashboards, strategic planning views. [UUPM]
- Not for: Detailed analyst dashboards, technical deep-dives, operational monitoring. [UUPM]
- Variant of [Data-Dense Dashboard](data-dense-dashboard.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FFFFFF; --color-surface: #F1F1F1; --color-ink: #141414; --color-muted: #6C6C6C;
  --color-rule: #D4D4D4; --color-edge: #8B8B8B;
  --color-accent: #2563EB; --color-link: #2563EB; --color-focus: #2563EB;
  --color-primary: #2563EB; --color-on-primary: #FFFFFF;
  --font-display: "IBM Plex Sans", system-ui, sans-serif; --font-body: "IBM Plex Sans", system-ui, sans-serif; --font-figures: "IBM Plex Mono", ui-monospace, monospace;
  --display-weight: 600; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `data`.
- Source colours [UUPM]: primary Brand colors, professional palette (blue/grey/white), accent for KPIs, red for alerts/concerns; secondary KPI highlight colors: positive (green), negative (red), neutral (grey), trend arrow colors.
- Source variables [UUPM]: `--kpi-font-size: 48px, --sparkline-height: 32px, --status-green: #22C55E, --status-yellow: #F59E0B, --status-red: #EF4444, --card-min-width: 280px`.
- Fonts [DERIVED]: IBM Plex Mono, IBM Plex Sans, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile not-recommended; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
- Frameworks: recharts, chartjs, d3; conversion ✗ Not applicable. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 18.42:1; ink on surface 16.31:1; muted on paper 5.25:1; link on paper 5.17:1; primary label on primary 5.17:1; focus ring on paper 5.17:1; control edge on paper 3.41:1. `--color-accent` on paper is 5.17:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] KPIs 4-6 maximum,
- [UUPM] Trends visible,
- [UUPM] Status colors clear,
- [UUPM] One-page view,
- [UUPM] Mobile simplified,
- [UUPM] Print-friendly layout
- [UUPM] Avoid it for: Detailed analyst dashboards, technical deep-dives, operational monitoring.

## Prompt and CSS keywords
- [UUPM] Prompt: Design an executive dashboard. Use: large KPI cards (4-6 max), trend sparklines, high-level summary only, clean layout with white space, traffic light indicators (red/yellow/green), at-a-glance insights, minimal detail.
- [UUPM] CSS: display: flex for KPI row, large font-size (24-48px) for metrics, sparkline SVG inline, status indicators (border-left color), card shadows for hierarchy, responsive breakpoints

## Choose when / avoid when
- Choose: C-suite dashboards, business summary reports, decision-maker dashboards, strategic planning views.
- Avoid: Detailed analyst dashboards, technical deep-dives, operational monitoring.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Weekly overview</h1><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:var(--space-sm)"><div class="surface" style="padding:var(--space-md)"><span class="tag">Orders</span><div class="fig" style="font-size:1.75rem">1,284</div></div><div class="surface" style="padding:var(--space-md)"><span class="tag">Returns</span><div class="fig" style="font-size:1.75rem">3.1%</div></div></div><div class="surface" style="padding:var(--space-md)"><table style="width:100%;border-collapse:collapse"><tr><th align=left>Region</th><th align=right>Value</th></tr><tr><td>North</td><td align=right class="fig">412</td></tr><tr><td>South</td><td align=right class="fig">388</td></tr></table></div><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Export</button><button class="btn btn--ghost">Filter</button></div></main>
```
