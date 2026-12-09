#!/usr/bin/env python3
"""Generate the SVG figures for The "Pro Enough" Guide to Creating with AI.

Pure standard library, no dependencies. Run from the repository root:
    python3 figures/make_figures.py
"""
from __future__ import annotations

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent

INK = "#0f172a"
MUTED = "#475569"
BORDER = "#cbd5e1"
SURFACE = "#f8fafc"
WHITE = "#ffffff"
BLUE = "#2563eb"
BLUE_SOFT = "#dbeafe"
RED = "#dc2626"
RED_SOFT = "#fee2e2"
GREEN = "#16a34a"
GREEN_SOFT = "#dcfce7"
AMBER = "#d97706"
AMBER_SOFT = "#fef3c7"
PURPLE = "#7c3aed"
PURPLE_SOFT = "#ede9fe"

FONT = "font-family=\"-apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif\""


def svg(width: int, height: int, body: str) -> str:
    markers = "".join(
        f'<marker id="arr-{n}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="{c}"/></marker>'
        for n, c in (("ink", INK), ("blue", BLUE), ("red", RED), ("green", GREEN), ("amber", AMBER))
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" {FONT}>\n<defs>{markers}</defs>\n'
        f'<rect width="{width}" height="{height}" fill="{WHITE}"/>\n{body}\n</svg>\n'
    )


def text(x, y, s, size=14, fill=INK, anchor="middle", weight="normal", italic=False):
    style = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{style}>{s}</text>')


def line(x1, y1, x2, y2, color=INK, w=2, arrow=None, dash=None):
    m = f' marker-end="url(#arr-{arrow})"' if arrow else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{m}{d}/>'


def rect(x, y, w, h, fill=SURFACE, stroke=BORDER, rx=6, sw=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def save(name, content):
    (OUT / name).write_text(content)
    print("wrote", name)


# ---------------------------------------------------------------------------
# 1. Diffusion: from noise to picture, a few steps at a time
def fig_diffusion():
    rnd = random.Random(7)
    n = 16                      # 16 x 16 "pixels"
    cell = 7
    # target: a simple lantern icon on a light background
    def target(i, j):
        cx, cy = 7.5, 8.5
        in_body = abs(i - cx) <= 3.5 and 5 <= j <= 12
        in_glow = (i - cx) ** 2 + (j - 8.5) ** 2 <= 4.5
        in_handle = (abs(i - cx) <= 2 and j == 3) or (j == 4 and abs(i - cx) in (2.5, 1.5))
        in_cap = abs(i - cx) <= 4.5 and j in (4, 13)
        if in_glow:
            return (250, 204, 21)
        if in_body:
            return (217, 119, 6)
        if in_cap or in_handle:
            return (15, 23, 42)
        return (226, 232, 240)
    noise = [[(rnd.randint(0, 255), rnd.randint(0, 255), rnd.randint(0, 255)) for _ in range(n)] for _ in range(n)]
    steps = [0.0, 0.35, 0.65, 0.88, 1.0]
    labels = ["pure noise", "step 10", "step 20", "step 30", "finished"]
    body = []
    panel = n * cell
    gap = 34
    x0 = 24
    for k, (a, lab) in enumerate(zip(steps, labels)):
        px = x0 + k * (panel + gap)
        py = 40
        for i in range(n):
            for j in range(n):
                t = target(i, j)
                z = noise[j][i]
                # add a little leftover noise even late in the process
                c = tuple(int((1 - a) * z[q] + a * t[q]) for q in range(3))
                body.append(f'<rect x="{px + i * cell}" y="{py + j * cell}" width="{cell}" height="{cell}" '
                            f'fill="rgb{c}"/>')
        body.append(f'<rect x="{px}" y="{py}" width="{panel}" height="{panel}" fill="none" stroke="{BORDER}"/>')
        body.append(text(px + panel / 2, py + panel + 22, lab, 13, MUTED))
        if k < len(steps) - 1:
            ax = px + panel + 5
            body.append(line(ax, py + panel / 2, ax + gap - 10, py + panel / 2, BLUE, 2, "blue"))
    W = x0 * 2 + 5 * panel + 4 * gap
    body.append(text(W / 2, 24, 'Each step removes a little noise, nudged toward the prompt "a glowing lantern"', 14))
    save("fig01_diffusion.svg", svg(W, 200, "\n".join(body)))


# ---------------------------------------------------------------------------
# 2. Song structure as a timeline with an energy curve
def fig_song_structure():
    parts = [("Intro", 4, BORDER), ("Verse 1", 8, BLUE_SOFT), ("Pre", 4, PURPLE_SOFT),
             ("Chorus", 8, AMBER_SOFT), ("Verse 2", 8, BLUE_SOFT), ("Pre", 4, PURPLE_SOFT),
             ("Chorus", 8, AMBER_SOFT), ("Bridge", 8, GREEN_SOFT), ("Chorus", 8, AMBER_SOFT),
             ("Outro", 4, BORDER)]
    energy = {"Intro": 0.25, "Verse 1": 0.45, "Verse 2": 0.5, "Pre": 0.65, "Chorus": 0.95,
              "Bridge": 0.55, "Outro": 0.3}
    total = sum(b for _, b, _ in parts)
    x0, W, y = 20, 700, 150
    scale = W / total
    body = []
    x = x0
    pts = []
    for name, bars, color in parts:
        w = bars * scale
        body.append(rect(x, y, w - 2, 46, color, MUTED, 4, 1))
        body.append(text(x + w / 2, y + 20, name, 12 if bars >= 8 else 11, INK, weight="bold"))
        body.append(text(x + w / 2, y + 37, f"{bars} bars", 11, MUTED))
        e = energy[name]
        pts.append((x + 4, y - 12 - e * 100))
        pts.append((x + w - 6, y - 12 - e * 100))
        x += w
    path = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts)
    body.append(f'<path d="{path}" fill="none" stroke="{RED}" stroke-width="2.5" stroke-linejoin="round"/>')
    body.append(text(x0, 22, "energy", 12, RED, "start"))
    # time axis at 100 BPM, 4/4: one bar = 2.4 s
    secs = total * 4 * 60 / 100
    body.append(line(x0, y + 62, x0 + W, y + 62, MUTED, 1))
    for s in range(0, int(secs) + 1, 30):
        tx = x0 + s / secs * W
        body.append(line(tx, y + 58, tx, y + 66, MUTED, 1))
        body.append(text(tx, y + 82, f"{s // 60}:{s % 60:02d}", 11, MUTED))
    body.append(text(x0 + W / 2, y + 104, f"{total} bars at 100 BPM in 4/4 = about {int(secs // 60)} min {int(round(secs % 60))} s", 13))
    save("fig02_song_structure.svg", svg(740, 270, "\n".join(body)))


# ---------------------------------------------------------------------------
# 3. Mesh anatomy: vertices, edges, faces, normals; triangles vs quads
def fig_mesh_anatomy():
    body = []
    # left: a little triangulated patch
    P = {"a": (60, 200), "b": (160, 120), "c": (250, 210), "d": (150, 280), "e": (60, 110)}
    tris = [("a", "b", "d"), ("b", "c", "d"), ("e", "b", "a")]
    for t in tris:
        pts = " ".join(f"{P[v][0]},{P[v][1]}" for v in t)
        body.append(f'<polygon points="{pts}" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>')
    for v, (x, y) in P.items():
        body.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>')
    # labels
    body.append(text(160, 108, "vertex (a point)", 12, INK))
    body.append(line(205, 165, 260, 140, MUTED, 1))
    body.append(text(268, 136, "edge (a line", 12, INK, "start"))
    body.append(text(268, 151, "between two)", 12, INK, "start"))
    body.append(text(112, 212, "face", 12, INK, weight="bold"))
    # normal arrow from face center
    body.append(line(185, 205, 185, 150, RED, 2.5, "red"))
    body.append(text(150, 318, "normal = which way the face points", 12, RED))
    body.append(text(150, 36, "A mesh is just three lists", 15, INK, weight="bold"))
    body.append(text(150, 56, "vertices, edges, faces", 13, MUTED))
    # right: quads vs tris on the same square
    ox = 380
    body.append(text(ox + 140, 36, "Same patch, two topologies", 15, INK, weight="bold"))
    for k, (label, quads) in enumerate((("quads: 4 faces", True), ("triangles: 8 faces", False))):
        bx = ox + k * 160
        by = 90
        s = 120
        body.append(rect(bx, by, s, s, GREEN_SOFT if quads else AMBER_SOFT, GREEN if quads else AMBER, 0, 2))
        body.append(line(bx + s / 2, by, bx + s / 2, by + s, GREEN if quads else AMBER, 2))
        body.append(line(bx, by + s / 2, bx + s, by + s / 2, GREEN if quads else AMBER, 2))
        if not quads:
            for dx, dy in ((0, 0), (s / 2, 0), (0, s / 2), (s / 2, s / 2)):
                body.append(line(bx + dx, by + dy, bx + dx + s / 2, by + dy + s / 2, AMBER, 2))
        body.append(text(bx + s / 2, by + s + 24, label, 13))
    body.append(text(ox + 140, 268, "Quads deform and edit nicely (animation).", 12, MUTED))
    body.append(text(ox + 140, 286, "GPUs and slicers turn everything into", 12, MUTED))
    body.append(text(ox + 140, 304, "triangles in the end anyway.", 12, MUTED))
    save("fig03_mesh_anatomy.svg", svg(700, 330, "\n".join(body)))


# ---------------------------------------------------------------------------
# 4. Polycount: the same silhouette at three budgets
def fig_polycount():
    body = []
    specs = [(6, "low poly", "a hexagon, not a circle"), (12, "medium", "a circle from across the room"),
             (48, "high poly", "a smooth circle up close")]
    for k, (seg, name, use) in enumerate(specs):
        cx = 120 + k * 230
        cy = 130
        r = 80
        pts = []
        for i in range(seg):
            a = 2 * math.pi * i / seg - math.pi / 2
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        body.append(f'<polygon points="{poly}" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>')
        for x, y in pts:
            body.append(line(cx, cy, x, y, BLUE, 0.8))
        # a sphere at "seg" segments and seg/2 rings has about seg*seg/2 faces
        faces = seg * seg // 2
        body.append(text(cx, 240, name, 15, INK, weight="bold"))
        body.append(text(cx, 260, f"{seg} sides around (~{faces:,} faces as a sphere)", 12, MUTED))
        body.append(text(cx, 280, f"reads as: {use}", 12, MUTED))
    save("fig04_polycount.svg", svg(700, 300, "\n".join(body)))


# ---------------------------------------------------------------------------
# 5. PBR texture maps
def fig_pbr():
    rnd = random.Random(3)
    body = []
    labels = [("base color", "the paint, no lighting"), ("roughness", "black glossy, white matte"),
              ("metallic", "white = metal"), ("normal", "fake bumps, purple-blue")]
    s = 120
    for k, (name, note) in enumerate(labels):
        x = 20 + k * 150
        y = 30
        if k == 0:
            body.append(rect(x, y, s, s, "#5b8c3a", INK, 0, 1))
            body.append(f'<rect x="{x}" y="{y + 70}" width="{s}" height="50" fill="#a16207"/>')
            body.append(f'<circle cx="{x + 60}" cy="{y + 95}" r="16" fill="#facc15"/>')
        elif k == 1:
            for i in range(12):
                for j in range(12):
                    g = 200 + rnd.randint(-40, 40) if j < 7 else 40 + rnd.randint(0, 30)
                    body.append(f'<rect x="{x + i * 10}" y="{y + j * 10}" width="10" height="10" fill="rgb({g},{g},{g})"/>')
        elif k == 2:
            body.append(rect(x, y, s, s, "#000000", INK, 0, 1))
            body.append(f'<rect x="{x}" y="{y + 70}" width="{s}" height="50" fill="#f1f5f9"/>')
        else:
            body.append(rect(x, y, s, s, "#8080ff", INK, 0, 1))
            for i in range(4):
                body.append(f'<circle cx="{x + 20 + i * 27}" cy="{y + 40}" r="9" fill="#a0a0ff" stroke="#6060e0"/>')
            body.append(f'<rect x="{x}" y="{y + 70}" width="{s}" height="6" fill="#60a0ff"/>')
        body.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none" stroke="{INK}"/>')
        body.append(text(x + s / 2, y + s + 22, name, 14, INK, weight="bold"))
        body.append(text(x + s / 2, y + s + 40, note, 11, MUTED))
    body.append(text(320, 236, "Same UV layout, four images: the renderer combines them per pixel.", 13))
    body.append(text(320, 254, "Here: mossy top, brass band (metal), a glowing lamp, bolts faked by the normal map.", 12, MUTED))
    save("fig05_pbr_maps.svg", svg(640, 270, "\n".join(body)))


# ---------------------------------------------------------------------------
# 6. Manifold problems
def fig_manifold():
    body = []
    titles = [("watertight", GREEN, "every edge shared by 2 faces"),
              ("hole", RED, "open (boundary) edges"),
              ("extra fin", RED, "edge shared by 3 faces"),
              ("flipped face", AMBER, "normal points inward")]
    for k, (title, color, note) in enumerate(titles):
        ox = 20 + k * 170
        oy = 50
        # an isometric cube
        f = [(ox + 75, oy), (ox + 140, oy + 35), (ox + 75, oy + 70), (ox + 10, oy + 35)]
        top = " ".join(f"{x},{y}" for x, y in f)
        left = f"{ox + 10},{oy + 35} {ox + 75},{oy + 70} {ox + 75},{oy + 150} {ox + 10},{oy + 115}"
        right = f"{ox + 75},{oy + 70} {ox + 140},{oy + 35} {ox + 140},{oy + 115} {ox + 75},{oy + 150}"
        if k == 1:
            body.append(f'<polygon points="{left}" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>')
            body.append(f'<polygon points="{right}" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>')
            body.append(f'<polygon points="{top}" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="6 4"/>')
        else:
            for p, fill in ((top, "#bfdbfe"), (left, BLUE_SOFT), (right, BLUE_SOFT)):
                if k == 3 and p == right:
                    fill = AMBER_SOFT
                body.append(f'<polygon points="{p}" fill="{fill}" stroke="{BLUE}" stroke-width="2"/>')
        if k == 2:
            body.append(f'<polygon points="{ox + 75},{oy + 70} {ox + 75},{oy + 150} {ox + 150},{oy + 175} {ox + 150},{oy + 95}" '
                        f'fill="{RED_SOFT}" stroke="{RED}" stroke-width="2" opacity="0.9"/>')
        if k == 3:
            body.append(line(ox + 110, oy + 95, ox + 90, oy + 105, RED, 2.5, "red"))
        if k == 0:
            body.append(line(ox + 110, oy + 95, ox + 135, oy + 82, GREEN, 2.5, "green"))
        body.append(text(ox + 75, 26, title, 15, color, weight="bold"))
        body.append(text(ox + 75, 236, note, 12, MUTED))
    save("fig06_manifold.svg", svg(700, 255, "\n".join(body)))


# ---------------------------------------------------------------------------
# 7. Printing: overhangs, supports, walls, resin drain holes
def fig_printing():
    body = []
    fx = 60   # shift of the FDM drawing
    body.append(text(fx + 170, 26, "FDM (filament)", 15, INK, weight="bold"))
    bed_y = 250
    body.append(line(10, bed_y, fx + 320, bed_y, INK, 4))
    body.append(text(fx + 170, bed_y + 20, "build plate", 11, MUTED))
    body.append(f'<circle cx="{fx + 170}" cy="160" r="70" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>')
    body.append(f'<rect x="{fx + 125}" y="222" width="30" height="28" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>')
    body.append(f'<rect x="{fx + 185}" y="222" width="30" height="28" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>')
    body.append(f'<rect x="{fx + 232}" y="140" width="70" height="18" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>')
    for sx in range(fx + 244, fx + 300, 12):
        body.append(line(sx, 160, sx, bed_y - 2, AMBER, 2, dash="3 3"))
    body.append(text(fx + 268, 128, "overhang", 12, RED))
    body.append(text(fx + 268, 275, "supports", 12, AMBER))
    # a 45-degree outward overhang that prints fine without support
    body.append(f'<polygon points="72,{bed_y - 2} 92,{bed_y - 2} 92,{bed_y - 62} 12,{bed_y - 62}" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="1.5"/>')
    body.append(text(12, 132, "overhangs to ~45°", 11, GREEN, "start"))
    body.append(text(12, 146, "print without", 11, GREEN, "start"))
    body.append(text(12, 160, "supports", 11, GREEN, "start"))
    body.append(f'<circle cx="{fx + 170}" cy="160" r="58" fill="none" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3 3"/>')
    body.append(text(fx + 170, 158, "wall", 12, INK))
    body.append(text(fx + 170, 173, "thickness", 12, INK))
    # resin panel: part hangs upside down from the plate
    ox = 430
    cx, cy, r = ox + 150, 175, 60
    body.append(text(cx, 26, "Resin (MSLA), upside down", 15, INK, weight="bold"))
    body.append(line(ox + 10, 50, ox + 290, 50, INK, 4))
    body.append(text(cx, 44, "build plate (the part hangs below it)", 11, MUTED))
    for dx in (-48, -30, -12, 12, 30, 48):
        yb = cy - math.sqrt(r * r - dx * dx)
        body.append(line(cx + dx * 0.6, 52, cx + dx, yb, AMBER, 1.8))
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PURPLE_SOFT}" stroke="{PURPLE}" stroke-width="2"/>')
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{r - 12}" fill="{WHITE}" stroke="{PURPLE}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    body.append(f'<circle cx="{cx - 34}" cy="{cy - 47}" r="5" fill="{WHITE}" stroke="{RED}" stroke-width="2.5"/>')
    body.append(text(cx, cy + 5, "hollowed shell", 12, PURPLE))
    body.append(text(cx + 70, 95, "supports", 12, AMBER, "start"))
    body.append(text(cx, 262, "drain/vent hole near the plate side", 12, RED))
    body.append(text(cx, 278, "(usually tilted 20-45° in the slicer)", 11, MUTED))
    save("fig07_printing.svg", svg(740, 295, "\n".join(body)))


# ---------------------------------------------------------------------------
# 8. Loop seam: hard cut vs crossfade
def fig_loop_seam():
    body = []
    W, H = 330, 150

    def wave(ox, oy, fixed):
        pts = []
        n = 300
        for i in range(n):
            t = i / n
            # last 40% is the end of the loop, then wrap to the start
            if t < 0.5:
                y = 0.8 * math.sin(2 * math.pi * 5.3 * t + 0.9)
            else:
                y = 0.8 * math.sin(2 * math.pi * 5.3 * (t - 0.5) - 0.4)
                if fixed and t < 0.62:
                    k = (t - 0.5) / 0.12
                    old = 0.8 * math.sin(2 * math.pi * 5.3 * t + 0.9)
                    y = old * math.cos(k * math.pi / 2) + y * math.sin(k * math.pi / 2)
            pts.append((ox + t * W, oy + H / 2 - y * H / 2.4))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        body.append(rect(ox, oy, W, H, SURFACE, BORDER, 4, 1))
        body.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
        body.append(line(ox + W / 2, oy - 6, ox + W / 2, oy + H + 6, MUTED, 1, dash="4 3"))
        body.append(text(ox + W / 4, oy + H + 22, "end of loop", 12, MUTED))
        body.append(text(ox + 3 * W / 4, oy + H + 22, "back to the start", 12, MUTED))

    wave(20, 40, False)
    body.append(text(185, 24, "Hard cut: a step at the seam = a click", 14, RED, weight="bold"))
    body.append(f'<circle cx="{20 + W / 2}" cy="{40 + H / 2}" r="22" fill="none" stroke="{RED}" stroke-width="2.5"/>')
    wave(370, 40, True)
    body.append(text(535, 24, "Crossfaded: the start blends in smoothly", 14, GREEN, weight="bold"))
    save("fig08_loop_seam.svg", svg(720, 225, "\n".join(body)))


# ---------------------------------------------------------------------------
# 9. UV unwrapping a cube
def fig_uv():
    body = []
    ox, oy = 40, 60
    top = f"{ox + 80},{oy} {ox + 160},{oy + 40} {ox + 80},{oy + 80} {ox},{oy + 40}"
    left = f"{ox},{oy + 40} {ox + 80},{oy + 80} {ox + 80},{oy + 170} {ox},{oy + 130}"
    right = f"{ox + 80},{oy + 80} {ox + 160},{oy + 40} {ox + 160},{oy + 130} {ox + 80},{oy + 170}"
    for p, c in ((top, "#bbf7d0"), (left, "#bfdbfe"), (right, "#fde68a")):
        body.append(f'<polygon points="{p}" fill="{c}" stroke="{INK}" stroke-width="2"/>')
    body.append(line(ox, oy + 40, ox + 80, oy + 80, RED, 4))
    body.append(text(ox + 80, oy + 200, "3D cube (red = a cut seam)", 12, MUTED))
    body.append(line(230, 150, 320, 150, BLUE, 2.5, "blue"))
    body.append(text(275, 138, "unwrap", 13, BLUE))
    # unfolded cross in the 0..1 UV square
    ux, uy, s = 360, 30, 240
    body.append(rect(ux, uy, s, s, WHITE, MUTED, 0, 1.5))
    c = s / 4
    faces = [(1, 0, "#bbf7d0"), (0, 1, "#bfdbfe"), (1, 1, "#fde68a"), (2, 1, "#fecaca"),
             (3, 1, "#e9d5ff"), (1, 2, "#fed7aa")]
    for i, j, col in faces:
        body.append(f'<rect x="{ux + i * c}" y="{uy + 30 + j * c}" width="{c}" height="{c}" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
    # mark the two split edges corresponding to the green/blue cut seam
    body.append(line(ux, uy + 30 + c, ux + c, uy + 30 + c, RED, 3))
    body.append(line(ux + c, uy + 30, ux + c, uy + 30 + c, RED, 3))
    body.append(text(ux, uy + s + 18, "(0,0)", 11, MUTED, "start"))
    body.append(text(ux + s, uy - 6, "(1,1)", 11, MUTED, "end"))
    body.append(text(ux + s / 2, uy + s + 36, "UV map: the texture image lives in this square", 12, MUTED))
    save("fig09_uv_unwrap.svg", svg(640, 310, "\n".join(body)))


if __name__ == "__main__":
    fig_diffusion()
    fig_song_structure()
    fig_mesh_anatomy()
    fig_polycount()
    fig_pbr()
    fig_manifold()
    fig_printing()
    fig_loop_seam()
    fig_uv()
