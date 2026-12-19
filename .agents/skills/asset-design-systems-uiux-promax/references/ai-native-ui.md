# AI-Native UI (UI UX Pro Max style)

Evidence labels: [UUPM] nextlevelbuilder/ui-ux-pro-max-skill `src/ui-ux-pro-max/data/styles.csv` row 43 (`ai-native-ui`), commit 11ca2b3, MIT · [DERIVED] computed or chosen here. Read 2026-11-28.

## Identity
- Catalogue #24 (CSV row 43) · General · status `active` · era 2020s AI-Era · complexity Low. Aliases: none. [UUPM]
- Keywords: Chatbot, conversational, voice, assistant, agentic, ambient, minimal chrome, streaming text, AI interactions. [UUPM]
- Effects and motion: Typing indicators (3-dot pulse), streaming text animations, pulse animations, context cards, smooth reveals. [UUPM]
- Best for: AI products, chatbots, voice assistants, copilots, AI-powered tools, conversational interfaces. [UUPM]
- Not for: Traditional forms, data-heavy dashboards, print-first content. [UUPM]

## Tokens

```css
:root {
  --color-paper: #F9FAFB; --color-surface: #ECEDEE; --color-ink: #141414; --color-muted: #6A6A6A;
  --color-rule: #CFD0D1; --color-edge: #888889;
  --color-accent: #6366F1; --color-link: #5E60EA; --color-focus: #6366F1;
  --color-primary: #5E60EA; --color-on-primary: #FFFFFF;
  --font-display: "Inter", system-ui, sans-serif; --font-body: "Inter", system-ui, sans-serif; --font-figures: var(--font-body);
  --display-weight: 700; --tracking-display: -0.02em;
  --radius-card: 10px; --radius-control: 10px; --rule-hair: 1px;
  --shadow-card: 0 1px 2px color-mix(in oklab, var(--color-ink) 8%, transparent), 0 10px 24px -14px color-mix(in oklab, var(--color-ink) 30%, transparent);
}
```

- [DERIVED] Palette and fonts are chosen here; the source gives the colour words and hex values below, no type and no roles. Effect family: `default`; type family: `swiss`.
- Source colours [UUPM]: primary Neutral + single accent, #6366F1 (AI Purple), #10B981 (Success), #F5F5F5 (Background); secondary Status indicators, streaming highlights, context card colors, subtle accent variations.
- Source variables [UUPM]: `--ai-accent: #6366F1, --user-bubble-bg: #E0E7FF, --ai-bubble-bg: #F9FAFB, --input-height: 48px, --typing-dot-size: 8px, --message-gap: 16px`.
- Fonts [DERIVED]: Inter, all on Google Fonts with the vietnamese subset; link: `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">`.
- [DERIVED] no black or white label reaches 4.5:1 on the accent; the primary button uses --color-link as its fill.
- The shared scale tokens come from [foundation](foundation.md).

## Modes and range
- Light mode supported, dark mode supported, preferred mode auto; this token block is the light one. [UUPM]
- Mobile adaptable; performance `cost:low|drivers:none`; accessibility `risk:low|requires:contrast-text-4.5,keyboard,visible-focus,reduced-motion`; RTL `partial`. [UUPM]
- Frameworks: tailwind, react; conversion ✓ High. [UUPM]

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
- [DERIVED] Contrast, measured with `scripts/contrast.py`: ink on paper 17.63:1; ink on surface 15.72:1; muted on paper 5.18:1; link on paper 4.63:1; primary label on primary 4.84:1; focus ring on paper 4.27:1; control edge on paper 3.39:1. `--color-accent` on paper is 4.27:1: decoration, glows and fills only, never text.
- [UUPM] Accessibility requires: contrast-text-4.5, keyboard, visible-focus, reduced-motion.
- [UUPM] Chat layout responsive,
- [UUPM] Typing indicator smooth,
- [UUPM] Input always visible,
- [UUPM] Context cards styled,
- [UUPM] AI responses distinct,
- [UUPM] User messages aligned right
- [UUPM] Avoid it for: Traditional forms, data-heavy dashboards, print-first content.

## Prompt and CSS keywords
- [UUPM] Prompt: Design an AI-native interface. Use: minimal chrome, conversational layout, streaming text area, typing indicators (3-dot pulse), context cards, subtle AI accent color (#6366F1), clean input field, response bubbles.
- [UUPM] CSS: chat bubble layout (flex-direction: column), typing animation (3 dots pulse), streaming text (overflow: hidden + animation), input: sticky bottom, context cards (border-left accent), minimal borders

## Choose when / avoid when
- Choose: AI products, chatbots, voice assistants, copilots, AI-powered tools, conversational interfaces.
- Avoid: Traditional forms, data-heavy dashboards, print-first content.

## Preview

Sample copy and figures are for the preview only; keep them out of a build.

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<main class="stage" style="min-height:640px;padding:var(--space-xl) var(--space-lg);display:grid;gap:var(--space-md);align-content:start"><h1 style="font-size:clamp(2rem,7vw,3rem)">AI-Native UI</h1><p class="lead">A short line about the product.</p><div style="display:flex;gap:var(--space-sm);flex-wrap:wrap"><button class="btn btn--primary">Get started</button><button class="btn btn--ghost">Learn more</button></div><div class="surface" style="padding:var(--space-lg);display:grid;gap:var(--space-xs)"><b>Feature</b><p>One sentence of supporting copy, with a <a href="#">link</a>.</p><span class="tag">Tag</span></div><input class="field" placeholder="Email" aria-label="Email"></main>
```
