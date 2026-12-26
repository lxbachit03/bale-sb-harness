# Setup

The skill's page renderer needs Node.js only. Four features need packages that Git does not hold.

| Feature | Needs |
| :--- | :--- |
| Visual check of a page or plan | `playwright-core`, Google Chrome |
| PPTX, MCP server | the npm packages |
| Video | `playwright-core`, Google Chrome, `ffmpeg`, `ffprobe` |

## Install

Follow [the install guide](../setup/README.md): packages, FFmpeg and a check for each feature. A
download needs the User's yes. Install in the folder of this skill that your host uses. `lesson-path`
uses the kit in its own mirror and needs none of these packages.

## Commands by name

The references call three commands by their package names. Here run the files:

| Name in the references | Run |
| :--- | :--- |
| `visual-explainer-video` | `node <this skill's directory>/video/render.mjs` |
| `visual-explainer-pptx` | `node <this skill's directory>/pptx/export.mjs` |
| `visual-explainer-mcp` | `node <this skill's directory>/mcp/server.mjs` |

The MCP server speaks over stdio. Adding it to a host's MCP settings needs the User's request.
The references also describe Pi and its Glimpse window; that extension is not part of this copy.
