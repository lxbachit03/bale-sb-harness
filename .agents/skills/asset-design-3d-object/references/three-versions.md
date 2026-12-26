# Pages on a Three.js later than 0.170

[Skill](../SKILL.md)

The light rules of the skill were tested on 0.170.0. The changes below come from the
[migration guide](https://github.com/mrdoob/three.js/wiki/Migration-Guide), read on
2026-12-25 up to r188; only what touches a baked model is listed. For a later release, read
the guide from r188 on.

| From | What changes | What to do |
| :--- | :--- | :--- |
| r180 | `RGBELoader` is now `HDRLoader` | Change the import |
| r181 | Reflections change; rough surfaces are a little brighter | Compare again |
| r182 | `PCFSoftShadowMap` is deprecated; `PCFShadowMap` is soft | Use `PCFShadowMap` |
| r183 | `RoomEnvironment` is lit from another place | Compare again when the page uses it |
| r183 | `GLTFLoader` reads `KHR_meshopt_compression` | Before r183 keep Blender's `EXT_` default |
| r187 | Environment maps are filtered in a new way | Compare again |
| r188 | Ambient and hemisphere lights also reflect. Metal is no longer black with one of them | Lower a fill light that sits beside an environment map |
| r188 | Baked occlusion is clearly weaker on bright and metal surfaces | Darken or bake the occlusion image again; keep `aoMapIntensity` at 1 or below |
| r188 | `GTAOPass`, `SSAOPass`, `SAOPass` and `SSRPass` are gone from the WebGL side | Rely on baked occlusion |

## New page or existing page

- **New page**: take the current release and apply the table.
- **Existing page that looks right**: keep its version. An upgrade changes the light and
  needs a reason, such as a feature the page lacks. Move about ten releases at a time, as
  the guide advises, and compare screenshots after each move.

`WebGLRenderer` stays the choice for one baked model. The manual still calls
`WebGPURenderer` experimental; it earns its place with thousands of particles or moving
lights, and `ShaderMaterial` and `EffectComposer` do not work in it.

Done when the version is written in the page code and the step 6 comparison was made on
that version.
