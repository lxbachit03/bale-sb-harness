# Financial Dashboard (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 36 (`financial-dashboard`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #73 (CSV row 36) · BI/Analytics · status `supplemental` · era 2020s Modern · complexity Medium. Aliases: none. [UUPM]
- Keywords: Revenue metrics, profit/loss visualization, budget tracking, financial ratios, portfolio performance, cash flow, audit trail. [UUPM]
- Effects and motion: Number animations (count-up), trend direction indicators, percentage change animations, profit/loss color transitions. [UUPM]
- Best for: Financial reporting, accounting dashboards, portfolio tracking, budget monitoring, banking analytics. [UUPM]
- Not for: Simple business dashboards, entertainment/social metrics, non-financial data. [UUPM]
- Variant of [Data-Dense Dashboard](data-dense-dashboard.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F3F4F6; --color-surface: #E6E7E9; --color-ink: #141414; --color-muted: #686869;
  --color-rule: #CACBCD; --color-edge: #858586;
  --color-accent: #003366; --color-link: #003366; --color-focus: #003366;
  --color-primary: #003366; --color-on-primary: #FFFFFF;
  --font-display: "IBM Plex Sans", system-ui, sans-serif; --font-body: "IBM Plex Sans", system-ui, sans-serif; --font-figures: "IBM Plex Mono", ui-monospace, monospace;
  --display-weight: 600; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `data`.
- Source colours [UUPM]: primary Financial colors: profit (green #22C55E), loss (red #EF4444), neutral (grey), trust (dark blue #003366); secondary Revenue highlight (green), expenses (red), budget variance (orange/red), balance (grey), accuracy (blue).
- Source variables [UUPM]: `--currency-symbol: $, --decimal-places: 2, --profit-color: #22C55E, --loss-color: #EF4444, --variance-threshold: 10%, --table-header-bg: #F3F4F6`.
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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 16.74:1; ink on surface 14.89:1; muted on paper 5.06:1; link on paper 11.46:1; primary label on primary 12.61:1; focus ring on paper 11.46:1; control edge on paper 3.35:1. `--color-accent` on paper is 11.46:1, text-safe.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Currency formatted,
- [UUPM] Decimals consistent,
- [UUPM] P&L clear,
- [UUPM] Budget variance shown,
- [UUPM] Audit trail complete,
- [UUPM] Export to Excel
- [UUPM] Avoid it for: Simple business dashboards, entertainment/social metrics, non-financial data.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a financial dashboard. Use: revenue/expense charts, profit margins, budget vs actual, cash flow waterfall, financial ratios, audit trail table, currency formatting, period comparisons.
- [UUPM] CSS: number formatting (Intl.NumberFormat), waterfall chart (positive/negative bars), variance coloring, table with totals row, sparkline for trends, sticky column headers

## Choose when / avoid when
- Choose: Financial reporting, accounting dashboards, portfolio tracking, budget monitoring, banking analytics.
- Avoid: Simple business dashboards, entertainment/social metrics, non-financial data.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Weekly overview</h1><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:var(--space-sm)"><div class="surface" style="padding:var(--space-md)"><span class="tag">Orders</span><div class="fig" style="font-size:1.75rem">1,284</div></div><div class="surface" style="padding:var(--space-md)"><span class="tag">Returns</span><div class="fig" style="font-size:1.75rem">3.1%</div></div></div><div class="surface" style="padding:var(--space-md)"><table style="width:100%;border-collapse:collapse"><tr><th align=left>Region</th><th align=right>Value</th></tr><tr><td>North</td><td align=right class="fig">412</td></tr><tr><td>South</td><td align=right class="fig">388</td></tr></table></div><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Export</button><button class="btn btn--ghost">Filter</button></div></main>
```
