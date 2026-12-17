#!/usr/bin/env python3
"""Hand-author a `cat now.md` terminal card SVG (same chrome as info-card.svg).

Edit ROWS to update what you're building / learning / open to.
STATIC=1 emits a frozen frame (no animation) for local previews.

Output: now-card.svg
"""
import os

OUT = "now-card.svg"
STATIC = os.environ.get("STATIC") == "1"

BG, BG2, FRAME = "#0d1117", "#111722", "#30363d"
TITLE_TEXT, KEY, VAL, ACCENT, DIM = "#7d8590", "#39d353", "#c9d1d9", "#58a6ff", "#8b949e"

W = 860
PAD, PAD_X, LINE_H = 20, 26, 21
TITLEBAR_H, STATUS_H = 30, 30
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
CMD = "cat now.md"

# ("sec", title) | ("bullet", text) | ("sub", text) | ("gap", "")
ROWS = [
    ("sec", "Building"),
    ("bullet", "Sentinela: open-source cold-chain monitoring for small businesses"),
    ("sub", "ESP32-S3 firmware in C++ · on-device anomaly detection · NestJS + Next.js · AI-written diagnoses"),
    ("bullet", "ble-sensor-node: C++17 protocol for reliable BLE transfers, ESP32 to iPhone (SwiftUI)"),
    ("gap", ""),
    ("sec", "Learning"),
    ("bullet", "English, every day"),
    ("gap", ""),
    ("sec", "Open to"),
    ("bullet", "Software Engineer (Web, Mobile or C++) and AI Engineer roles"),
    ("bullet", "Freelance: websites, apps and AI agents"),
]


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def anim(begin: float) -> str:
    if STATIC:
        return ""
    return (
        f'<animate attributeName="opacity" from="0" to="1" dur="0.35s" '
        f'begin="{begin:.2f}s" fill="freeze"/>'
        f'<animateTransform attributeName="transform" type="translate" '
        f'from="8 0" to="0 0" dur="0.35s" begin="{begin:.2f}s" fill="freeze"/>'
    )


def main() -> None:
    body = []
    y = 58
    i = 0
    op = 1 if STATIC else 0
    for kind, text in ROWS:
        if kind == "gap":
            y += 8
            continue
        b = 0.15 * i
        if kind == "sec":
            inner = f'<text x="{PAD_X}" y="{y}" fill="{ACCENT}" font-weight="bold">{esc("~ " + text)}</text>'
        elif kind == "bullet":
            inner = (f'<text x="{PAD_X}" y="{y}" fill="{KEY}">&#8226;</text>'
                     f'<text x="{PAD_X+16}" y="{y}" fill="{VAL}">{esc(text)}</text>')
        else:  # sub
            inner = f'<text x="{PAD_X+16}" y="{y}" fill="{DIM}" font-size="12">{esc(text)}</text>'
        body.append(f'<g opacity="{op}">{inner}{anim(b)}</g>')
        y += LINE_H
        i += 1

    H = y - LINE_H + 22 + STATUS_H
    line_y = H - STATUS_H
    status_y = line_y + 19
    cursor_x = PAD + len(f"Gildaciolopes@github:~$ {CMD} ") * 13 * 0.6
    blink = ('' if STATIC else '<animate attributeName="opacity" values="1;1;0;0" '
             'keyTimes="0;0.5;0.51;1" dur="1s" repeatCount="indefinite"/>')
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" font-family="{FONT}" font-size="13">',
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{BG2}"/><stop offset="1" stop-color="{BG}"/></linearGradient></defs>',
        f'<rect width="{W}" height="{H}" rx="12" fill="url(#bg)"/>',
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="none" stroke="{FRAME}"/>',
        f'<line x1="0" y1="{TITLEBAR_H}" x2="{W}" y2="{TITLEBAR_H}" stroke="{FRAME}"/>',
        f'<circle cx="{PAD}" cy="{TITLEBAR_H/2}" r="5" fill="#ff5f56"/>',
        f'<circle cx="{PAD+16}" cy="{TITLEBAR_H/2}" r="5" fill="#ffbd2e"/>',
        f'<circle cx="{PAD+32}" cy="{TITLEBAR_H/2}" r="5" fill="#27c93f"/>',
        f'<text x="{W/2:.0f}" y="{TITLEBAR_H/2 + 4:.0f}" fill="{TITLE_TEXT}" '
        f'text-anchor="middle" font-size="12">Gildaciolopes@github: ~$ {CMD}</text>',
        *body,
        f'<line x1="0" y1="{line_y}" x2="{W}" y2="{line_y}" stroke="{FRAME}"/>',
        f'<text x="{PAD}" y="{status_y}" fill="{TITLE_TEXT}">Gildaciolopes@github:~$ '
        f'<tspan fill="{VAL}">{CMD}</tspan></text>',
        f'<rect x="{cursor_x:.0f}" y="{status_y-12}" width="8" height="14" fill="{VAL}">{blink}</rect>',
        "</svg>",
    ]
    open(OUT, "w").write("\n".join(out))
    print(f"[now] wrote {OUT}{' (STATIC)' if STATIC else ''}")


if __name__ == "__main__":
    main()
