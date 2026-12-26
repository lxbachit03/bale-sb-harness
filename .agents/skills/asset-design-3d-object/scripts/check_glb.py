"""Print what a .glb costs a web page and take its images out.

python -I check_glb.py model.glb [--images OUT_DIR]

Reads the file only. Exit 0: within the limits. 1: a row is marked OVER. 2: unreadable.
Limits: Khronos 3D Commerce publishing targets (2020), one item on a mobile page.
The GPU limit is this skill's own figure, since no official one exists.
"""
import argparse
import json
import os
import struct
import sys

MB = 1_000_000
MAX_FILE, MAX_TRIANGLES, MAX_DRAWS, MAX_SIDE, MAX_GPU = 3 * MB, 150_000, 20, 2048, 68 * MB
EXT = {"image/png": "png", "image/jpeg": "jpg", "image/webp": "webp", "image/ktx2": "ktx2"}


def read_glb(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:4] != b"glTF":
        raise ValueError("not a binary glTF file")
    size, kind = struct.unpack_from("<II", data, 12)
    if kind != 0x4E4F534A:
        raise ValueError("first chunk is not JSON")
    doc = json.loads(data[20:20 + size])
    return doc, data[28 + size:], len(data)


def measure(d):
    """Return kind, width, height and mip levels stored in the file (None: made on load)."""
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return ("image/png", *struct.unpack_from(">II", d, 16), None)
    if d[:2] == b"\xff\xd8":
        at = 2
        while at + 9 < len(d):
            marker, length = d[at + 1], struct.unpack_from(">H", d, at + 2)[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack_from(">HH", d, at + 5)
                return "image/jpeg", w, h, None
            at += 2 + length
    if d[:4] == b"RIFF" and d[8:12] == b"WEBP":
        if d[12:16] == b"VP8X":
            w, h = (int.from_bytes(d[i:i + 3], "little") + 1 for i in (24, 27))
        elif d[12:16] == b"VP8L":
            bits = int.from_bytes(d[21:25], "little")
            w, h = (bits & 0x3FFF) + 1, (bits >> 14 & 0x3FFF) + 1
        else:
            w, h = (v & 0x3FFF for v in struct.unpack_from("<HH", d, 26))
        return "image/webp", w, h, None
    if d[:12] == b"\xabKTX 20\xbb\r\n\x1a\n":
        w, h = struct.unpack_from("<II", d, 20)
        return "image/ktx2", w, h, struct.unpack_from("<I", d, 40)[0]
    raise ValueError("unknown image format")


def drawn_meshes(doc):
    """Mesh index per node of the shown scene, so a mesh used twice counts twice."""
    nodes, scenes = doc.get("nodes", []), doc.get("scenes", [])
    todo = list(scenes[doc.get("scene", 0)].get("nodes", [])) if scenes else []
    while todo:
        node = nodes[todo.pop()]
        todo += node.get("children", [])
        if "mesh" in node:
            yield node["mesh"]


def sources(texture):
    ext = texture.get("extensions", {})
    for name in ("KHR_texture_basisu", "EXT_texture_avif", "EXT_texture_webp"):
        if name in ext:
            return ext[name].get("source")
    return texture.get("source")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("glb")
    parser.add_argument("--images", metavar="OUT_DIR", help="write every image here")
    args = parser.parse_args()
    try:
        doc, blob, size = read_glb(args.glb)
    except (OSError, ValueError, struct.error) as error:
        print(f"RESULT: unreadable ({error})")
        return 2

    over = []

    def row(label, value, limit, shown, allowed):
        bad = value > limit
        if bad:
            over.append(label)
        print(f"{'OVER' if bad else 'ok':5}{label}: {shown} (limit {allowed})")

    draws = triangles = 0
    for index in drawn_meshes(doc):
        for prim in doc["meshes"][index]["primitives"]:
            draws += 1
            source = prim.get("indices", prim["attributes"].get("POSITION"))
            count, mode = doc["accessors"][source]["count"], prim.get("mode", 4)
            triangles += count // 3 if mode == 4 else max(count - 2, 0) if mode in (5, 6) else 0
    row("file size", size, MAX_FILE, f"{size / MB:.2f} MB", "3 MB")
    row("triangles", triangles, MAX_TRIANGLES, f"{triangles:,}", "150,000")
    row("draw calls", draws, MAX_DRAWS, draws, "20")

    used = {sources(t) for t in doc.get("textures", [])}
    gpu, side, lines = 0, 0, []
    if args.images:
        os.makedirs(args.images, exist_ok=True)
    for i, image in enumerate(doc.get("images", [])):
        name = image.get("name") or f"image{i}"
        if "bufferView" not in image:
            lines.append(f"     {i} {name}: outside the file, not checked")
            continue
        view = doc["bufferViews"][image["bufferView"]]
        start = view.get("byteOffset", 0)
        raw = blob[start:start + view["byteLength"]]
        try:
            kind, w, h, levels = measure(raw)
        except (ValueError, struct.error) as error:
            lines.append(f"     {i} {name}: {error}, not checked")
            continue
        cost = w * h * (1 if levels else 4) * (4 / 3 if levels != 1 else 1)
        note = ""
        if levels == 1 and max(w, h) > 1:
            note = "; ONE MIP LEVEL, looks speckled when shrunk"
            over.append("mip levels")
        if i in used:
            gpu, side = gpu + cost, max(side, w, h)
        else:
            note += "; spare copy, downloaded but not shown"
        lines.append(f"     {i} {name}: {EXT[kind]} {w} x {h}, {len(raw) / MB:.2f} MB in the file, "
                     f"{cost / MB:.1f} MB on the GPU{note}")
        if args.images:
            safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in name)
            with open(os.path.join(args.images, f"{i}-{safe}.{EXT[kind]}"), "wb") as f:
                f.write(raw)
    row("largest image side", side, MAX_SIDE, f"{side} px", "2048 px")
    row("image memory on the GPU", gpu, MAX_GPU, f"{gpu / MB:.1f} MB",
        "68 MB, about three 2048 x 2048 images")
    print("images:", *(lines or ["     none"]), sep="\n")

    print("materials:")
    for i, m in enumerate(doc.get("materials", [])):
        pbr = m.get("pbrMetallicRoughness", {})
        have = [k for k in ("baseColorTexture", "metallicRoughnessTexture") if k in pbr]
        have += [k for k in ("normalTexture", "occlusionTexture", "emissiveTexture") if k in m]
        have += sorted(m.get("extensions", {}))
        print(f"     {i} {m.get('name', '')}: {', '.join(have) or 'NO IMAGE, constants only'}; "
              f"color {pbr.get('baseColorFactor', [1, 1, 1, 1])}, "
              f"metallic {pbr.get('metallicFactor', 1)}, roughness {pbr.get('roughnessFactor', 1)}")
    print("parts:", ", ".join(n.get("name", "?") for n in doc.get("nodes", []) if "mesh" in n))
    print("extensions:", ", ".join(doc.get("extensionsUsed", [])) or "none")
    print("RESULT:", "over on " + ", ".join(dict.fromkeys(over)) if over else "within the limits")
    return 1 if over else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
