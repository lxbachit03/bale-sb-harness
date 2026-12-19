# Data-Dense Dashboard (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 28 (`data-dense-dashboard`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #65 (CSV row 28) · BI/Analytics · status `active` · era 2020s Modern · complexity Medium. Aliases: Data-Dense. [UUPM]
- Keywords: Multiple charts/widgets, data tables, KPI cards, minimal padding, grid layout, space-efficient, maximum data visibility. [UUPM]
- Effects and motion: Hover tooltips, chart zoom on click, row highlighting on hover, smooth filter animations, data loading spinners. [UUPM]
- Best for: Business intelligence dashboards, financial analytics, enterprise reporting, operational dashboards, data warehousing. [UUPM]
- Not for: Marketing dashboards, consumer-facing analytics, simple reporting. [UUPM]
- Variants: [Heat Map & Heatmap Style](heat-map-and-heatmap-style.md), [Executive Dashboard](executive-dashboard.md), [Real-Time Monitoring](real-time-monitoring.md), [Drill-Down Analytics](drill-down-analytics.md), [Comparative Analysis Dashboard](comparative-analysis-dashboard.md), [Predictive Analytics](predictive-analytics.md), [User Behavior Analytics](user-behavior-analytics.md), [Financial Dashboard](financial-dashboard.md), [Sales Intelligence Dashboard](sales-intelligence-dashboard.md). [UUPM]

## Tokens

```css
:root {
  --color-paper: #F5F5F5; --color-surface: #EAEAEA; --color-ink: #333333; --color-muted: #6F6F6F;
  --color-rule: #D3D3D3; --color-edge: #8C8C8C;
  --color-accent: #2563EB; --color-link: #2563EB; --color-focus: #2563EB;
  --color-primary: #2563EB; --color-on-primary: #FFFFFF;
  --font-display: "IBM Plex Sans", system-ui, sans-serif; --font-body: "IBM Plex Sans", system-ui, sans-serif; --font-figures: "IBM Plex Mono", ui-monospace, monospace;
  --display-weight: 600; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `data`.
- Source colours [UUPM]: primary Neutral primary (light grey/white #F5F5F5), data colors (blue/green/red), dark text #333333; secondary Chart colors: success (green #22C55E), warning (amber #F59E0B), alert (red #EF4444), neutral (grey).
- Source variables [UUPM]: `--grid-gap: 8px, --card-padding: 12px, --font-size-small: 12px, --table-row-height: 36px, --sidebar-width: 240px, --header-height: 56px`.
- Fonts [DERIVED]: IBM Plex Mono, IBM Plex Sans, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] paper, ink and accent were reassigned in review from the source colours.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile conditional; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 11.59:1; ink on surface 10.50:1; muted on paper 4.61:1; link on paper 4.74:1; primary label on primary 5.17:1; focus ring on paper 4.74:1; control edge on paper 3.08:1. `--color-accent` on paper is 4.74:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Grid layout 12 columns,
- [UUPM] KPI cards responsive,
- [UUPM] Tables sortable,
- [UUPM] Filters functional,
- [UUPM] Loading states for data,
- [UUPM] Export functionality
- [UUPM] Avoid it for: Marketing dashboards, consumer-facing analytics, simple reporting.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a data-dense dashboard. Use: multiple chart widgets, KPI cards row, data tables with sorting, minimal padding (8-12px), efficient grid layout, filter sidebar, dense but readable typography, maximum information density.
- [UUPM] CSS: display: grid, grid-template-columns: repeat(12, 1fr), gap: 8px, padding: 12px, font-size: 12-14px, overflow: auto for tables, compact card design, sticky headers

## Choose when / avoid when
- Choose: Business intelligence dashboards, financial analytics, enterprise reporting, operational dashboards, data warehousing.
- Avoid: Marketing dashboards, consumer-facing analytics, simple reporting.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Weekly overview</h1><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:var(--space-sm)"><div class="surface" style="padding:var(--space-md)"><span class="tag">Orders</span><div class="fig" style="font-size:1.75rem">1,284</div></div><div class="surface" style="padding:var(--space-md)"><span class="tag">Returns</span><div class="fig" style="font-size:1.75rem">3.1%</div></div></div><div class="surface" style="padding:var(--space-md)"><table style="width:100%;border-collapse:collapse"><tr><th align=left>Region</th><th align=right>Value</th></tr><tr><td>North</td><td align=right class="fig">412</td></tr><tr><td>South</td><td align=right class="fig">388</td></tr></table></div><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Export</button><button class="btn btn--ghost">Filter</button></div></main>
```
