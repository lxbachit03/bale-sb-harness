# A .glb looks wrong on the page

[Skill](../SKILL.md)

First split the file from the page: import the `.glb` into an empty Blender scene, add a
light and render it. Wrong there too means the file; right there means the page.

| Look | Likely cause | Check |
| :--- | :--- | :--- |
| Black | Blank baked colour image | Take the image out of the `.glb` and look at it |
| Black | Metal without an environment map (up to r187) | Metallic value and `scene.environment` |
| Black after WebGL came back | The environment map was lost with the context | Rebuild it in `webglcontextrestored` |
| Black | No light in the scene | Lights and environment in the page code |
| Plain white | Node texture was never baked | No `baseColorTexture` in the JSON |
| Smooth or blocky shape | Modifiers not applied | Point count; `export_apply` |
| Pale colours | AgX tone mapping | Compare with Neutral on both sides |
| Speckled, worse when small | KTX2 images with one mip level | `ONE MIP LEVEL` in [check_glb.py](../scripts/check_glb.py) |
| Light changed after an upgrade | Three.js light rules changed | [three-versions.md](three-versions.md) |
| Page reloads or goes blank on a phone | Too much image memory | GPU row in [check_glb.py](../scripts/check_glb.py); `webglcontextlost` |
| Nothing shows | Decoder missing, or the model is outside the camera's view | Console; `extensionsRequired`; bounding box |

A missing `metallicFactor` or `roughnessFactor` in the JSON means 1, not 0.

A blank bake usually means the colour was not wired through Emission for `EMIT`, or the
target image node was not the active one. Fix the source `.blend`, then redo steps 3 and 4
of the skill.

Done when the cause is shown by a check, not only by the look.
