"""Checks a model file before it goes to Roblox, and moves its painted colours to the scale Roblox expects.
  python -I tools/check_model.py model.glb [--parts] [--no-studs] [--budget 60000]
  python -I tools/check_model.py model.glb --to-roblox out.glb
Reads .glb only. Needs only Python. Exit code 1 when something is wrong. Traps behind the checks: skills/roblox-models/references/into-roblox.md"""
import argparse
import json
import math
import struct
import sys

LIMIT, BONES = 20000, 4
FORM = {5120: ("b", 1, 127), 5121: ("B", 1, 255), 5122: ("h", 2, 32767), 5123: ("H", 2, 65535), 5125: ("I", 4, 1), 5126: ("f", 4, 1)}
WIDE = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
MARK = "colours_for_roblox"


def load(path):
    b = open(path, "rb").read()
    if b[:4] != b"glTF":
        sys.exit("not a .glb file")
    n = struct.unpack_from("<I", b, 12)[0]
    doc = json.loads(b[20:20 + n])
    return doc, bytearray(b[28 + n:]) if len(b) > 28 + n else bytearray()


def save(path, doc, data):
    j = json.dumps(doc, separators=(",", ":")).encode()
    j += b" " * (-len(j) % 4)
    data = bytes(data) + b"\0" * (-len(data) % 4)
    with open(path, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(data)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(data), b"BIN\0") + data)


def where(doc, i):
    a = doc["accessors"][i]
    v = doc["bufferViews"][a["bufferView"]]
    form, size, top = FORM[a["componentType"]]
    wide = WIDE[a["type"]]
    return a, form, wide, top, v.get("byteOffset", 0) + a.get("byteOffset", 0), v.get("byteStride") or wide * size


def read(doc, data, i):
    a, form, wide, top, start, step = where(doc, i)
    s = struct.Struct("<" + str(wide) + form)
    return [s.unpack_from(data, start + k * step) for k in range(a["count"])]


def times(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def matrix(n):
    if "matrix" in n:
        m = n["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    x, y, z, w = n.get("rotation", (0, 0, 0, 1))
    s, t = n.get("scale", (1, 1, 1)), n.get("translation", (0, 0, 0))
    r = [[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)], [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)], [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]]
    return [[r[i][j] * s[j] for j in range(3)] + [t[i]] for i in range(3)] + [[0, 0, 0, 1]]


def det(m):
    return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])


def look(doc, data, mesh):
    """Triangles, points, and everything that can be wrong inside one mesh."""
    out = dict(tris=0, empty=0, open=0, colour=True, studs=True, normal=True, points=[], bones=0, off=0.0)
    for p in mesh["primitives"]:
        a = p["attributes"]
        if p.get("mode", 4) != 4:
            out.setdefault("odd", True)
            continue
        pts = read(doc, data, a["POSITION"])
        ix = [i[0] for i in read(doc, data, p["indices"])] if "indices" in p else list(range(len(pts)))
        out["colour"] &= "COLOR_0" in a
        out["studs"] &= "TEXCOORD_0" in a
        out["normal"] &= "NORMAL" in a
        same = {}
        key = [same.setdefault(tuple(round(c, 4) for c in q), len(same)) for q in pts]
        edges = {}
        for k in range(0, len(ix) - 2, 3):
            q = ix[k:k + 3]
            u, v, w = (pts[i] for i in q)
            e, f = [v[i] - u[i] for i in range(3)], [w[i] - u[i] for i in range(3)]
            c = (e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0])
            out["tris"] += 1
            if math.sqrt(sum(i * i for i in c)) < 1e-9:
                out["empty"] += 1
                continue
            t = [key[i] for i in q]
            for m, n in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                edges[(min(m, n), max(m, n))] = edges.get((min(m, n), max(m, n)), 0) + 1
        out["open"] += sum(1 for n in edges.values() if n == 1)
        out["points"] += pts
        if "JOINTS_1" in a:
            out["bones"] = 8
        if "WEIGHTS_0" in a:
            top = where(doc, a["WEIGHTS_0"])[3]
            for r in read(doc, data, a["WEIGHTS_0"]):
                r = [i / top for i in r]
                out["bones"] = max(out["bones"], sum(i > 1e-4 for i in r))
                out["off"] = max(out["off"], abs(sum(r) - 1))
    return out


def to_roblox(doc, data, path):
    if (doc["asset"].get("extras") or {}).get(MARK):
        sys.exit("the colours of this file have been moved already. A second time makes them pale.")
    seen, dark = set(), [0, 0, 0]
    for m in doc["meshes"]:
        for p in m["primitives"]:
            i = p["attributes"].get("COLOR_0")
            if i is None or i in seen:
                continue
            seen.add(i)                                 # parts may share a mesh: touch it once
            a, form, wide, top, start, step = where(doc, i)
            s = struct.Struct("<3" + form)
            for k in range(a["count"]):
                c = [min(1, max(0, v / top)) for v in s.unpack_from(data, start + k * step)]
                e = [12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055 for v in c]
                s.pack_into(data, start + k * step, *(e if form == "f" else [round(v * top) for v in e]))
                dark = [dark[0] + sum(c) / 3, dark[1] + sum(e) / 3, dark[2] + 1]
            for side in ("min", "max"):
                a.pop(side, None)
    if not seen:
        sys.exit("no painted colours in this file, nothing to move")
    doc["asset"].setdefault("extras", {})[MARK] = True
    save(path, doc, data)
    print(f"{path}: {len(seen)} sets of colours, mean {dark[0] / dark[2]:.3f} -> {dark[1] / dark[2]:.3f}. Compare it in Studio with the picture he accepted.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--parts", action="store_true", help="list every part")
    p.add_argument("--no-studs", action="store_true", help="this game has no stud skin, so no texture coordinates are needed")
    p.add_argument("--budget", type=int, help="triangles for the whole model")
    p.add_argument("--to-roblox", metavar="OUT")
    a = p.parse_args()
    doc, data = load(a.file)
    if a.to_roblox:
        return to_roblox(doc, data, a.to_roblox)
    nodes, meshes = doc.get("nodes", []), doc.get("meshes", [])
    parent = {c: i for i, n in enumerate(nodes) for c in n.get("children", [])}

    def world(i):
        m = matrix(nodes[i])
        return times(world(parent[i]), m) if i in parent else m
    seen, bad, note, rows, names = {}, [], [], [], {}
    lo, hi, total, half_open, hollow = [math.inf] * 3, [-math.inf] * 3, 0, [], []
    for i, n in enumerate(nodes):
        if "mesh" not in n:
            continue
        name, k = n.get("name", f"node {i}"), n["mesh"]
        names[name] = names.get(name, 0) + 1
        r = seen[k] = seen.get(k) or look(doc, data, meshes[k])
        W = [[float(r_ == c) for c in range(4)] for r_ in range(4)] if "skin" in n else world(i)
        box = [[math.inf] * 3, [-math.inf] * 3]
        for q in r["points"]:
            for c in range(3):
                v = W[c][0] * q[0] + W[c][1] * q[1] + W[c][2] * q[2] + W[c][3]
                box[0][c], box[1][c] = min(box[0][c], v), max(box[1][c], v)
        lo, hi = [min(*v) for v in zip(lo, box[0])], [max(*v) for v in zip(hi, box[1])]
        total += r["tris"]
        rows.append((name, r["tris"], [round(y - x, 1) for x, y in zip(*box)], [round(W[c][3], 2) for c in range(3)]))
        if r["tris"] > LIMIT:
            bad.append(f"{name}: {r['tris']} triangles, Roblox takes {LIMIT} for one mesh and cuts the rest away by itself")
        if not r["tris"]:
            bad.append(f"{name}: no triangles")
        if r["bones"] > BONES:
            bad.append(f"{name}: a point follows more than {BONES} bones")
        if r["off"] > .01:
            bad.append(f"{name}: the shares of the bones do not add up to one (off by {r['off']:.2f})")
        if r["empty"]:
            hollow.append(f"{name} {r['empty']}")
        if det(W) < 0:
            note.append(f"{name}: mirrored by a negative scale. Bake it into the mesh, or it may arrive inside out")
        if any(abs(math.sqrt(sum(W[r_][c] ** 2 for r_ in range(3))) - 1) > .001 for c in range(3)):
            note.append(f"{name}: a scale that is not 1. Apply it before the export")
        if r["open"]:
            half_open.append(name)
    if not rows:
        sys.exit("no parts in this file")
    few = lambda q: ", ".join(q[:6]) + (f" and {len(q) - 6} more" if len(q) > 6 else "")
    of = lambda what: [n.get("name", "?") for n in nodes if "mesh" in n and not seen[n["mesh"]][what]]
    if of("colour"):
        note.append(f"no painted colours: {few(of('colour'))}")
    if of("studs") and not a.no_studs:
        note.append(f"no texture coordinates, so a stud skin or any other picture cannot show: {few(of('studs'))}")
    if of("normal"):
        note.append(f"no normals: {few(of('normal'))}")
    twice = [n for n, k in names.items() if k > 1]
    if twice:
        bad.append(f"several parts have the same name: {few(twice)}")
    copies = [n for n in names if n[-4:-3] == "." and n[-3:].isdigit()]
    if copies:
        note.append(f"names of copies: {few(copies)}")
    if half_open:
        note.append(f"open edges, so light may shine through or a side is missing: {few(half_open)}. Fine where nobody can look")
    if hollow:
        note.append(f"triangles without a surface, they cost and show nothing: {few(hollow)}")
    if a.budget and total > a.budget:
        bad.append(f"{total} triangles, the budget is {a.budget}")
    if any("COLOR_0" in q["attributes"] for m in meshes for q in m["primitives"]) and not (doc["asset"].get("extras") or {}).get(MARK):
        note.append("this tool has not moved the colours for Roblox yet (--to-roblox). If somebody else did, leave them")
    if a.parts:
        for name, t, size, at in sorted(rows, key=lambda q: -q[1]):
            print(f"  {name:28} {t:6} triangles  size {size}  origin {at}")
    big = max(rows, key=lambda q: q[1])
    print(f"{a.file}: {len(rows)} parts, {total} triangles, largest {big[0]} with {big[1]}")
    print(f"  {hi[0] - lo[0]:.1f} wide, {hi[1] - lo[1]:.1f} high, {hi[2] - lo[2]:.1f} deep, lowest point {lo[1]:.2f}. One unit is one stud")
    for b in bad:
        print("  WRONG:", b)
    for b in note:
        print("  note:", b)
    print("The file is fine. Whether it looks right, only eyes can say." if not bad else f"{len(bad)} to repair")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
