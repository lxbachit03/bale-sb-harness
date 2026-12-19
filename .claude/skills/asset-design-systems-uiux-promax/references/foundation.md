# Foundation (the shared layer under every UI UX Pro Max style)

Evidence labels: [HALLMARK] the scale tokens and base stylesheet are copied from this Harness's `asset-design-systems-hallmark/references/foundation.md` (Nutlope/hallmark at 04977e1, MIT; notice in [NOTICE.md](../NOTICE.md)) · [UUPM] UI UX Pro Max `styles.csv` at 11ca2b3 (MIT) · [DERIVED] chosen here. Read 2026-11-28.

A style reference sets palette, faces, radius, depth, effect family and controls. It does not set the type scale, spacing, durations or canvas; those sit here and bind every style. A build carries this block and the base stylesheet together with one style's token block and recipes.

## Scale tokens

```css
:root {
  --space-3xs: 2px; --space-2xs: 4px; --space-xs: 8px; --space-sm: 12px; --space-md: 16px; --space-lg: 24px; --space-xl: 40px; --space-2xl: 64px; --space-3xl: 96px; --space-4xl: 144px;
  --text-xs: 0.8125rem; --text-sm: 0.875rem; --text-md: 1rem; --text-lg: 1.25rem; --text-xl: 1.5625rem; --text-2xl: 1.953rem; --text-3xl: 2.441rem;
  --text-display-s: clamp(2.25rem, 4vw + 0.5rem, 3.75rem); --text-display: clamp(2.75rem, 5vw + 1rem, 5.25rem);
  --text-section: clamp(2rem, 2.5vw + 1rem, 3.5rem); --text-title: clamp(1.25rem, 0.75vw + 0.875rem, 1.625rem); --text-lead: clamp(1.125rem, 0.35vw + 1rem, 1.375rem);
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1); --ease-in: cubic-bezier(0.7, 0, 0.84, 0); --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --dur-micro: 120ms; --dur-short: 220ms; --dur-long: 420ms;
  --color-error: oklch(52% 0.19 27); --color-success: oklch(50% 0.12 150);
  --container: 1440px; --gutter: 64px; --gap-columns: 32px; --section-gap-s: 120px; --section-gap: 144px; --section-gap-l: 176px;
  --z-base: 1; --z-raised: 10; --z-dropdown: 100; --z-sticky: 200; --z-sticky-nav: 300; --z-modal: 400; --z-toast: 500; --z-tooltip: 600;
}
```

For a dark style (its Modes line says "this token block is the dark one") add this pair after the block, so status colours stay legible on dark paper. For an app or mobile screen, shrink the type scale: display 1.728rem, section 1.2rem, title and lead 1rem.

```css no-preview
:root { --color-error: oklch(72% 0.15 27); --color-success: oklch(76% 0.13 150); }
```

## Base stylesheet

```css
*, *::before, *::after { box-sizing: border-box; }
html, body { overflow-x: clip; }
html { scrollbar-color: var(--color-muted) var(--color-paper); scroll-padding-top: var(--space-3xl); }
body { margin: 0; background: var(--color-paper); color: var(--color-ink); font-family: var(--font-body); font-size: var(--text-md); line-height: 1.55; -webkit-font-smoothing: antialiased; caret-color: var(--color-accent); }
::selection { background: color-mix(in oklab, var(--color-accent) 22%, transparent); color: var(--color-ink); }
:focus-visible { outline: 2px solid var(--color-focus); outline-offset: 2px; }
a { color: inherit; text-decoration-thickness: 1px; text-underline-offset: 0.16em; }
h1, h2, h3 { margin: 0; font-family: var(--font-display); font-weight: var(--display-weight, 700); font-synthesis: none; letter-spacing: var(--tracking-display); line-height: 1.05; overflow-wrap: break-word; min-width: 0; text-wrap: balance; }
h1 { max-width: 20ch; font-size: var(--text-display); } h2 { max-width: 30ch; font-size: var(--text-section); } h3 { max-width: 40ch; font-size: var(--text-title); line-height: 1.2; }
.lead { font-size: var(--text-lead); line-height: 1.45; max-width: 52ch; }
p { margin: 0; text-wrap: pretty; }
p:not([class]) { max-width: 65ch; }
img, video { max-width: 100%; height: auto; display: block; }
svg { display: block; }
[hidden] { display: none !important; }
button, input, select, textarea { font: inherit; }
.container { width: 100%; max-width: var(--container); margin-inline: auto; padding-inline: var(--gutter); box-sizing: border-box; }
.num, .figure, td.num { font-variant-numeric: tabular-nums; }
.visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
@media (max-width: 60rem) { :root { --gutter: 24px; --section-gap-s: 80px; --section-gap: 96px; --section-gap-l: 120px; } }
@media (max-width: 40rem) { :root { --gutter: 16px; --section-gap-s: 56px; --section-gap: 72px; --section-gap-l: 96px; --gap-columns: 16px; } }
@media (prefers-reduced-motion: reduce) { *:not(.keep-motion), *:not(.keep-motion)::before, *:not(.keep-motion)::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; } }
```

Every style's token block declares `--color-paper`, `--color-ink`, `--color-muted`, `--color-accent`, `--color-focus`, `--font-display`, `--font-body`, `--tracking-display` and `--display-weight`; the base reads them. The recipes also read `--color-surface`, `--color-rule`, `--color-edge`, `--color-link`, `--color-primary`, `--color-on-primary`, `--font-figures`, `--radius-card`, `--radius-control` and `--shadow-card`.

## The Floor

Rules for every build in every style; no style waives them. [DERIVED] from the UI UX Pro Max accessibility columns and the Hallmark Floor.

- Tokens only: colour and font-family come from the declared `:root` tokens; no literal colour or font stack after that block.
- Contrast: body text 4.5:1, large text, icons, focus rings and control edges 3:1, measured with `scripts/contrast.py`. `--color-accent` is text-safe only where the reference's Guardrails say so; `--color-link` always is.
- Keyboard and focus: every interactive element is reachable by keyboard and has an instant `:focus-visible` ring; touch targets 44px or more.
- Motion: never `transition: all`; never animate `width`, `height`, `top` or `left`; every animation has a `prefers-reduced-motion: reduce` branch and the content shows with scripting off. Glass and blur keep an opaque fallback (`@supports not (backdrop-filter...)` and `prefers-reduced-transparency`).
- Overflow: `overflow-x: clip` on `html` and `body`, never `hidden` or `100vw`; grid tracks `minmax(0, 1fr)`; display heads wrap.
- Honesty: invent no metric, testimonial, logo wall or case-study count; a missing fact is a visible dashed slot. The preview's sample figures stay out of a build.
- RTL: a style whose RTL level is `partial` or `caveats` keeps its direction-bound effects (offset shadows, slanted lines, arrows) mirrored or removed under `[dir="rtl"]`. [UUPM]

## Defaults a style may override

- Type: at most two families plus one figures face; at most three weights on a page; body 16px or more, line-height 1.5 to 1.65, measure 45 to 75ch; `tabular-nums` on compared figures.
- Controls: 44 to 52px tall on a page (app screens 36 to 44px with a 44px hit area); one filled primary a view; disabled = opacity 0.55 plus `cursor: not-allowed` plus the native attribute.
- Motion values: durations `--dur-micro` 120ms, `--dur-short` 220ms, `--dur-long` 420ms; `--ease-out` for arrivals, `--ease-in` for exits; at most one reveal a page. A style's Effects line may ask for more (parallax, kinetic type); keep it behind the reduced-motion branch.
- Canvas: 12 columns inside a 1440px container, gutter 64px (24px under 60rem, 16px under 40rem); 6 to 9 sections on a page.
- Copy: use the owner's nouns; section heads 6 words or fewer; a button names its verb.
