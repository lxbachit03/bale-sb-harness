# Match the light of a Cycles render

[Skill](../SKILL.md)

The page copies the lamps, not the light simulation. Light that bounces between surfaces
stays missing, so areas under an overhang are darker than in Cycles.

## Reference render

Render the exported `.glb`, not the original scene, with the page camera. Then every
difference comes from light, not from the material.

Before a long render check Preferences > System > Cycles Render Devices: with `None`,
Cycles uses the CPU even when the scene says GPU. In the DemoGold study that was 45 s
against 10 s. It is the User's preference for every file, so ask before changing it. A
background script can set the device for its own run without saving it.

## Lamps

1. Convert places from Blender `(x, y, z)` to Three.js `(x, z, -y)`.
2. Build a small scene with one bright plane per area lamp, same size, facing its target.
   Its colour is the lamp colour times `power / (pi * width * height)`. The background is
   the world colour times its strength.
3. Turn it into the environment map with `PMREMGenerator.fromScene`. Centre it on the
   model: subtract the model's middle from each lamp place.
4. The environment casts no shadow. Add a directional light at each main lamp, the
   strongest one with a shadow map, and lower the diffuse part of the environment so the
   light is not counted twice. Set these strengths by eye against the reference.

Point, spot and sun lamps can come through `export_lights` instead.

## Compare

Show the page and the reference side by side on the same background. Check in this order:
places of the reflections, light and dark side, colour tint, creases, metal.

Working example: `LAMPS`, `studio()` and `SOFT` in `mock-sources/gold-landing/js/chess3d.js`
(local only, Git ignores it); figures in the
[build notes](<../../../../harness-vault/10 - Harnesses/BASE/R&D/gold-landing-clone-research/research_notes/Cloning a chess-themed landing page with self-made 3D art works without a build step/build-notes.md>).
