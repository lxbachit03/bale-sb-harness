# Real-Time Monitoring (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 31 (`real-time-monitoring`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #68 (CSV row 31) · BI/Analytics · status `supplemental` · era 2020s Modern · complexity Medium. Aliases: Real-Time, Real-Time Monitor. [UUPM]
- Keywords: Live data updates, status indicators, alert notifications, streaming data visualization, active monitoring, streaming charts. [UUPM]
- Effects and motion: Real-time chart animations, alert pulse/glow, status indicator blink animation, smooth data stream updates, loading effect. [UUPM]
- Best for: System monitoring dashboards, DevOps dashboards, real-time analytics, stock market dashboards, live event tracking. [UUPM]
- Not for: Historical analysis, long-term trend reports, archived data dashboards. [UUPM]
- Variant of [Data-Dense Dashboard](data-dense-dashboard.md): read it for the family; this file holds what differs. [UUPM]

## Tokens

```css
:root {
  --color-paper: #FAFAF7; --color-surface: #EDEDEA; --color-ink: #141414; --color-muted: #6A6A69;
  --color-rule: #D0D0CE; --color-edge: #888887;
  --color-accent: #22C55E; --color-link: #00851C; --color-focus: #00A842;
  --color-primary: #22C55E; --color-on-primary: #0B0B0B;
  --font-display: "IBM Plex Sans", system-ui, sans-serif; --font-body: "IBM Plex Sans", system-ui, sans-serif; --font-figures: "IBM Plex Mono", ui-monospace, monospace;
  --display-weight: 600; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `data`.
- Source colours [UUPM]: primary Alert colors: critical (red #FF0000), warning (orange #FFA500), normal (green #22C55E), updating (blue animation); secondary Status indicator colors, chart line colors varying by metric, streaming data highlight colors.
- Source variables [UUPM]: `--pulse-animation: pulse 2s infinite, --alert-z-index: 1000, --live-indicator: #22C55E, --critical-color: #DC2626, --update-interval: 5s, --toast-duration: 5s`.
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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.62:1; ink on surface 15.71:1; muted on paper 5.18:1; link on paper 4.59:1; primary label on primary 8.64:1; focus ring on paper 3.01:1; control edge on paper 3.39:1. `--color-accent` on paper is 2.18:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Live updates working,
- [UUPM] Alert sounds optional,
- [UUPM] Connection status shown,
- [UUPM] Auto-refresh indicated,
- [UUPM] Critical alerts prominent,
- [UUPM] Offline fallback
- [UUPM] Avoid it for: Historical analysis, long-term trend reports, archived data dashboards.

## Prompt and CSS keywords
- [UUPM] Prompt: Design a real-time monitoring dashboard. Use: live status indicators (pulsing), streaming charts, alert notifications, connection status, auto-refresh indicators, critical alerts prominent, system health overview.
- [UUPM] CSS: animation: pulse for live, WebSocket for streaming, position: fixed for alerts, status-dot with animation, chart real-time updates, notification toast, connection indicator

## Choose when / avoid when
- Choose: System monitoring dashboards, DevOps dashboards, real-time analytics, stock market dashboards, live event tracking.
- Avoid: Historical analysis, long-term trend reports, archived data dashboards.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:2rem">Weekly overview</h1><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:var(--space-sm)"><div class="surface" style="padding:var(--space-md)"><span class="tag">Orders</span><div class="fig" style="font-size:1.75rem">1,284</div></div><div class="surface" style="padding:var(--space-md)"><span class="tag">Returns</span><div class="fig" style="font-size:1.75rem">3.1%</div></div></div><div class="surface" style="padding:var(--space-md)"><table style="width:100%;border-collapse:collapse"><tr><th align=left>Region</th><th align=right>Value</th></tr><tr><td>North</td><td align=right class="fig">412</td></tr><tr><td>South</td><td align=right class="fig">388</td></tr></table></div><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Export</button><button class="btn btn--ghost">Filter</button></div></main>
```
