# Layer 1 Agents

Model-specific add-on prompts, one file per exact model identifier, for
example `gemini-3.8-flash-high.md`.

[layers/README.md](../../README.md) owns the matching and loading rules.

- [DeepSeek V4.1 Flash, max](deepseek-v4.1-flash-max.md)
- [Gemini 3.8 Flash, high](gemini-3.8-flash-high.md)
- [reasons-and-purposes.md](reasons-and-purposes.md): why each add-on exists.
  Like this README, it never matches a model identifier and never loads.

## Adding a model-specific add-on prompt

1. Confirm the runtime's exact model and effective effort. Use the model
   ID alone when the runtime omits effort. Use kebab-case for the filename.
2. Create `docs-harness/layers/layer-<N>/agents/<identifier>.md`. Use a new
   layer only for a separately ordered stage. Keep `agents/` flat. The
   User excluded provider subfolders and family-wide instructions on
   2026-09-26.
3. Give `## Activation` one enable checkbox. Only the User changes it.
   Optionally record the reason in `agents/reasons-and-purposes.md`.
   Reserve model identifiers for loadable prompts.

[Layer 1](../README.md)
