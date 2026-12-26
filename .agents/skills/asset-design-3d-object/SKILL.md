---
name: asset-design-3d-object
description: Blender to web. Model in Blender, export a checked .glb and show it with Three.js. Use when an object is designed or edited in Blender, when a web page needs a 3D model, when a .glb looks wrong on a page, or when a page must match a Blender render.
---

# Asset Design: 3D Object

The `.glb` is a **lossy** hand-off: it carries shape, image textures, a few material
numbers and animation. Everything else is baked into images before export or rebuilt in
Three.js after it. The exporter drops most of the rest without a message, so the file
itself is the proof, not the exit code.

For a `.glb` that already exists and looks wrong, follow
[wrong-look.md](references/wrong-look.md) instead of the steps. For a `.glb` to judge or make
lighter, start at the check in step 4.

Facts here were tested with Blender 5.3.1 and Three.js 0.170.0. When the page uses a later
Three.js, or you choose the version of a new page, read
[three-versions.md](references/three-versions.md) before step 3: occlusion, reflections and
fill lights changed.

## 1. Choose the route

| The page needs | Route |
| :--- | :--- |
| No turning or interaction | Render a picture or video in Blender; stop there |
| Only a viewer to turn one model | Steps 2 to 4, then `<model-viewer>` |
| Simple lathe-like or data-driven shapes | Write the geometry in Three.js; go to step 5 |
| A distinct shape with interaction | All steps |
| Exactly the Cycles look | Pre-rendered frames, one per angle; live Three.js only comes close |
| A real place, an organic shape, or thousands of moving particles | Other techniques fit better: see the [study](<../../../harness-vault/10 - Harnesses/BASE/R&D/web-3d-design-research/reports/Web 3D design approaches 2026.md>) and ask the User |

Tell the User the route and its reason in one line. Done when one row is chosen.

## 2. Model

Design through **Blender MCP**: shape, proportions, materials, light and camera, in a window
the User can watch and edit. Read [blender-mcp.md](references/blender-mcp.md) first; it has the
start, the working rules and the known faults.

Run `blender -b --factory-startup --python <script> -- <args>` for work that leaves no design
choice (bakes, final renders, exports, checks), and for the design too when the
`mcp__blender__*` tools are missing. In that case tell the User why, and that it runs without
a window. Save the `.blend` as the source.

- Real size in metres, base at height 0, origin at the turning point, scale applied.
- One clear object name per part the page moves or recolours.
- UVs without overlap on every part that gets a baked image.
- A small bevel on every edge; a perfectly sharp edge looks fake.

Write the target size and place of each part before modelling. After it, print the real
bounding box of each part, with modifiers applied, and compare the numbers. Then render the
same fixed views (front, side, top, page camera) after every change. Numbers catch gaps,
floating parts and wrong proportions that a picture hides.

Done when the `.blend` is saved, every part matches its numbers, and the views show the
intended shape.

## 3. Bake

List each material input and where its value comes from. An input survives as a constant
or as an image texture wired to Principled BSDF. Bake every other one with Cycles:

- **Colour**: wire the colour into an Emission shader and bake `EMIT`. A `DIFFUSE` bake
  turns metal black.
- **Metallic**: also through Emission; it has no bake type. **Roughness**: `ROUGHNESS`.
- **Normal**: `NORMAL`, for bump and high-poly detail.
- **Occlusion** (optional): `AO`. It darkens creases that Three.js leaves too bright.

Pack occlusion, roughness and metallic into the red, green and blue of one image. Set it
and the normal map to `Non-Color`. Occlusion reaches the file only through a node group
named `glTF Material Output` with an input named `Occlusion`.

Keep each base colour channel between 30 and 243 (sRGB), metallic at 0 or 1, and let
roughness vary a little across a surface. Bake occlusion with only the parts that stay
together, since the shadow of a part that moves stays behind.

Subsurface has no place in the file: approximate it in the colour or accept the loss.

A failed bake can still end with exit code 0 and leave a blank image, so open every baked
image.

Done when every input on the list is a constant or an image that shows its pattern, and a
render with the baked materials looks like the original.

## 4. Export and check

`bpy.ops.export_scene.gltf` with `export_format='GLB'`. Off by default, so set when needed:
`export_apply` (modifiers), `use_selection`, `export_cameras`, `export_lights`. Area lamps
and world light never export; plan the light in step 5.

Then run [check_glb.py](scripts/check_glb.py) from this skill's folder. It reads the file and
changes nothing:

```text
python -I <skill folder>/scripts/check_glb.py <model.glb> --images <empty folder>
```

It prints file size, triangles, draw calls, image sizes, memory on the graphics card,
materials and extensions, and marks each value over the limit for one model on a phone page.
Compare its lists with step 3: a material that lost its texture shows `NO IMAGE`. Open every
image it writes, because the list proves that a texture exists, not what it shows. A flat
baked image follows the UVs: bands, cuts and stretching at the poles are normal. Look at it on
the model before calling it a fault.

For an `OVER` row, fix the cause in the `.blend` and export again. Without the `.blend`, import
the `.glb` into an empty Blender scene, shrink its images with `image.scale` and `image.pack`,
and export to a new file as `WEBP`: a repacked JPEG otherwise leaves as a larger PNG. Render
both files from the same view and compare them. This took `king.glb` from 123 MB to 39 MB on
the graphics card.

| Over on | Fix |
| :--- | :--- |
| Image side, GPU memory | Bake smaller: 2048 for the main colour, 1024 or 512 for the rest. WebP and JPEG shrink the download only; every pixel is unpacked on the graphics card |
| File size | Smaller images first, then `export_image_format='WEBP'`, then `export_meshopt_compression_enable` or `export_draco_mesh_compression_enable`, one of the two; each needs its decoder on the page |
| Triangles | Fewer segments; put the detail in the normal map |
| Draw calls | Join parts that never move apart and share a material |

- `WEBP` stores no PNG or JPEG copy: Three.js reads it, but keep `AUTO` for a file that
  other viewers open.
- KTX2 keeps images compressed on the graphics card, about four times smaller. It pays off
  with several 2048 images. Blender 5.3.1 writes it with one mip level, which looks speckled,
  so it takes a separate tool such as glTF-Transform or gltfpack: untested here, and an
  install to ask the User about.

The warning "More than one shader node tex image used for a texture" is expected for the
packed image of step 3.

Done when every item on the step 3 list is in the file or named as an accepted loss, every
image was opened, and the check reports `within the limits` or the User accepted the rows
that are over.

## 5. Show

- Serve the page over HTTP. Pin the Three.js version, addons included.
- `GLTFLoader` sets the colour space of its textures; set it by hand only on textures you
  load yourself. Call `setMeshoptDecoder`, `setDRACOLoader` or `setKTX2Loader` when the file
  lists that extension.
- Give the scene an environment map. Metal without one is black up to r187.
- Occlusion maps dim environment light only. A directional light needs a shadow map.
- Ground a standing object with a soft dark plane under its base; it needs no lamp.
- Match the tone mapping to Blender's view transform: `AgX` (Blender's default) with
  `AgXToneMapping`, `Khronos PBR Neutral` with `NeutralToneMapping`. AgX mutes strong
  colours such as gold; choose Neutral on both sides to keep them.
- Draw only when something moved and the canvas is on screen; cap the pixel ratio at 2.

**Load in this order**, so the visitor sees the object at once and never a blank or frozen
canvas:

1. A real `<img>` of the model with fixed `width` and `height`, `alt` text and
   `fetchpriority="high"`. Take it from the first frame of the page itself, so the swap does
   not jump; a Blender render has other light. A canvas does not count for Largest Contentful Paint, and Chromium
   skips an image that fills the whole screen.
2. After the page has loaded, `import()` the 3D code. Keep the picture and stop here for
   reduced data (`navigator.connection.saveData`) or when WebGL is missing.
3. Set the lights, the environment and the tone mapping, then `await renderer.compileAsync`
   and call `renderer.initTexture` for each texture.
4. Draw one frame, then show the canvas and hide the picture.
5. On `webglcontextlost`, call `preventDefault` and show the picture again. On
   `webglcontextrestored`, build the environment map again before the canvas returns.

**Controls**, required by WCAG 2.2 level AA:

- Dragging to turn also has two visible buttons, left and right. Arrow keys alone do not
  replace them, since a touch visitor has no keyboard.
- Motion that starts by itself, scrolling into view included, stops within five seconds or
  has a visible pause button. Reduced motion starts with it off.
- The page keeps its own scroll: `touch-action: pan-y` on the canvas, and the wheel stays free.

When the page must look like a Blender render, follow
[match-cycles-light.md](references/match-cycles-light.md).

Done when screenshots show the picture before the 3D is ready, the model at desktop width, at
phone width and after a turn made with a button, and the console is clean. A model that stands
still in a hidden browser pane proves nothing: `requestAnimationFrame` can stop there while
`visibilityState` says `visible`. Headless Chrome may ask for reduced motion, so set
`prefers-reduced-motion` in the test.

## 6. Compare and report

Put a Blender render and a page screenshot side by side, same angle. Name each visible
difference as fixed or accepted. Measure frame times while the model moves, in a visible
tab.

Report the route, whether the design ran through Blender MCP or headless, the Three.js version, the rows of the step 4 check, accepted losses, frame
times and what was not tested, such as real phones, other browsers and weak graphics cards.
