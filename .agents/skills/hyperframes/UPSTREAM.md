# Upstream

The 21 HyperFrames skills in this folder's parent come from
https://github.com/heygen-com/hyperframes, tag `v0.8.181`
(`ae02e5aceff4742e5d72c20f0859eb3e6b449035`), Apache-2.0: see [LICENSE](LICENSE).

`embedded-captions`, `faceless-explainer`, `figma`, `general-video`, `hyperframes`, `hyperframes-animation`, `hyperframes-audio`, `hyperframes-cli`, `hyperframes-core`, `hyperframes-creative`, `hyperframes-keyframes`, `hyperframes-registry`, `hyperframes-studio`, `media-use`, `motion-graphics`, `music-to-video`, `pr-to-video`, `product-launch-video`, `remotion-to-hyperframes`, `slideshow`, `talking-head-recut`.

Changes made to them:

- Motion Studio's installer pins every `npx hyperframes` to `hyperframes@0.8.181`.
- `agents/openai.yaml` with `allow_implicit_invocation: false`, for Codex.
- In Claude Code, `skillOverrides` in `.claude/settings.json` lists them by name only. Motion
  Studio and these skills call each other through the Skill tool, so keep them callable.
- This file and `LICENSE` were added.
