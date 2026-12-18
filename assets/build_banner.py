"""Builds assets/banner.svg: the Deep Field header, fonts subset and embedded.

Run: python3 assets/build_banner.py <dir with bricolage.ttf and geistmono.ttf>
Fonts: google/fonts ofl/bricolagegrotesque and ofl/geistmono (OFL).
"""
import base64
import io
import random
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

W, H = 1280, 280
KICK = "// AI ENGINEER · MILAN"
NAME = "Thomas Cantuti"
TAG_A, TAG_B = "Building agentic AI ", "systems."


def font_b64(path, text, axes):
    f = TTFont(path)
    f = instancer.instantiateVariableFont(f, axes)
    s = subset.Subsetter(subset.Options())
    s.populate(text=text)
    s.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def stars(rng, px, py, pr):
    out = []
    for i in range(110):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        if (x - px) ** 2 + (y - py) ** 2 < (pr + 30) ** 2:
            continue
        r = rng.choice([0.5, 0.6, 0.7, 0.9, 1.2])
        tw = f' class="tw" style="animation-delay:{rng.uniform(0, 6):.1f}s"' if i % 6 == 0 else ""
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#edf2f9" opacity="{rng.uniform(.2, .8):.2f}"{tw}/>')
    return "\n    ".join(out)


def main(font_dir):
    d = Path(font_dir)
    display = font_b64(d / "bricolage.ttf", NAME + TAG_A + TAG_B, {"wght": 300, "wdth": 84, "opsz": 96})
    mono = font_b64(d / "geistmono.ttf", KICK, {"wght": 400})
    px, py, pr = 1130, 250, 170  # planet rising from the bottom-right corner
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Thomas Cantuti. AI Engineer. Building agentic AI systems.">
  <style>
    @font-face {{ font-family: "D"; src: url(data:font/woff2;base64,{display}) format("woff2"); }}
    @font-face {{ font-family: "M"; src: url(data:font/woff2;base64,{mono}) format("woff2"); }}
    .d {{ font-family: "D", "Avenir Next", system-ui, sans-serif; font-weight: 300; }}
    .m {{ font-family: "M", ui-monospace, Menlo, monospace; }}
    .tw {{ animation: tw 5s ease-in-out infinite; }}
    @keyframes tw {{ 0%, 100% {{ opacity: .15; }} 50% {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .tw {{ animation: none; }} }}
  </style>
  <defs>
    <radialGradient id="body" cx="30%" cy="22%" r="85%"><stop offset="0" stop-color="#9fe6ff"/><stop offset=".3" stop-color="#2f8fc0"/><stop offset=".7" stop-color="#0d2c4a"/><stop offset="1" stop-color="#04060b"/></radialGradient>
    <radialGradient id="atmo" cx="50%" cy="50%" r="50%"><stop offset=".8" stop-color="#62d2ff" stop-opacity="0"/><stop offset=".87" stop-color="#62d2ff" stop-opacity=".35"/><stop offset="1" stop-color="#62d2ff" stop-opacity="0"/></radialGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="#04060b"/>
    {stars(random.Random(7), px, py, pr)}
    <circle cx="{px}" cy="{py}" r="{pr + 30}" fill="url(#atmo)"/>
    <circle cx="{px}" cy="{py}" r="{pr}" fill="url(#body)"/>
  </g>
  <text x="72" y="92" class="m" font-size="15" letter-spacing=".6" fill="#62d2ff">{KICK}</text>
  <text x="68" y="172" class="d" font-size="84" letter-spacing="-1.5" fill="#edf2f9">{NAME}</text>
  <text x="72" y="226" class="d" font-size="34" fill="#a9b5c7">{TAG_A}<tspan fill="#62d2ff">{TAG_B}</tspan></text>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="#96b9e6" stroke-opacity=".13"/>
</svg>
'''
    out = Path(__file__).with_name("banner.svg")
    out.write_text(svg)
    print(out, len(svg) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1])
