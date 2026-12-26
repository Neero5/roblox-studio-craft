"""Checks movement files: python -I tools/check_moves.py moves.json [name ...] [--turn 60] [--rig other.json]
Format: skills/roblox-animation/references/movement-files.md. Exit code 1 when something is wrong. Needs only Python."""
import argparse
import json
import math
import sys


def angle(a, b):
    """Degrees between two turns (x, y, z, w)."""
    return 2 * math.degrees(math.acos(min(1.0, abs(sum(p * q for p, q in zip(a, b))))))


def far(a, b):
    return math.dist(a[:3], b[:3])


def check(name, m, limit):
    bad, note = [], []
    n, joints = m.get("steps"), m.get("joints") or {}
    if not joints:
        return [f"{name}: no joint moves"], note
    n = n or max(len(r) for r in joints.values())
    pace = (n - 1) / m["seconds"] if m.get("seconds") else 30
    for j, rows in joints.items():
        if len(rows) != n:
            bad.append(f"{j} has {len(rows)} steps, the movement has {n}")
            continue
        if any(len(r) != 7 for r in rows):
            bad.append(f"{j}: a step does not have seven numbers")
            continue
        if any(not math.isfinite(v) for r in rows for v in r):
            bad.append(f"{j}: a step is not a number")
            continue
        off = max(abs(math.sqrt(sum(v * v for v in r[3:])) - 1) for r in rows)
        if off > 0.01:
            bad.append(f"{j}: a turn is not one long (off by {off:.3f})")
            continue
        worst = max(((angle(a[3:], b[3:]), i) for i, (a, b) in enumerate(zip(rows, rows[1:]), 1)), default=(0, 0))
        if worst[0] > limit:
            bad.append(f"{j} turns {worst[0]:.0f} degrees in one step at {worst[1] / pace:.2f} s")
        if m.get("loop") and n > 3:
            if far(rows[0], rows[-1]) > 0.06 or angle(rows[0][3:], rows[-1][3:]) > 1:
                bad.append(f"{j} jumps where the loop closes ({far(rows[0], rows[-1]):.2f} studs, {angle(rows[0][3:], rows[-1][3:]):.1f} degrees)")
            else:
                step = lambda a, b: [q - p for p, q in zip(a[:3], b[:3])]
                change = lambda p, q: math.dist(p, q) * pace
                seam = change(step(rows[-2], rows[-1]), step(rows[0], rows[1]))
                usual = max((change(step(rows[i - 1], rows[i]), step(rows[i], rows[i + 1])) for i in range(1, n - 1)), default=0)
                if seam > 12 and seam > 1.3 * usual:
                    note.append(f"{j} changes speed by {seam:.0f} studs a second where the loop closes. A foot that lands there may do that, anything else is a jerk")
    if not m.get("loop"):
        rest = [0, 0, 0, 0, 0, 0, 1]
        for word, i in (("begin", 0), ("end", -1)):
            away = [j for j, r in joints.items() if len(r) == n and len(r[i]) == 7 and (far(r[i], rest) > 0.3 or angle(r[i][3:], rest[3:]) > 3)]
            if away:
                note.append(f"does not {word} at rest ({len(away)} joints, first {away[0]}). Fine if another movement joins there (M6)")
    return bad, note


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("names", nargs="*")
    p.add_argument("--turn", type=float, default=60)
    p.add_argument("--rig", help="another file with joints: every joint used here must exist there")
    a = p.parse_args()
    doc = json.load(open(a.file, encoding="utf-8"))
    moves = doc["moves"] if "moves" in doc else {"movement": doc}
    known = None
    if a.rig:
        rig = json.load(open(a.rig, encoding="utf-8"))["joints"]
        known = {j["name"] for j in rig} if isinstance(rig, list) else set(rig)
    wrong = 0
    for n in a.names or moves:
        if n not in moves:
            sys.exit(f"no movement called {n}. There are: {', '.join(moves)}")
        bad, note = check(n, moves[n], a.turn)
        if known is not None:
            bad += [f"{j} is not a joint of the rig" for j in moves[n].get("joints", {}) if j not in known]
        wrong += bool(bad)
        print(f"{'WRONG' if bad else 'OK   '} {n}: {moves[n].get('seconds')} s, {'goes round' if moves[n].get('loop') else 'once'}")
        for b in bad:
            print("      ", b)
        for b in note:
            print("       note:", b)
    print("The numbers are fine. Whether it looks right, only eyes can say." if not wrong else f"{wrong} with something wrong")
    sys.exit(1 if wrong else 0)


if __name__ == "__main__":
    main()
