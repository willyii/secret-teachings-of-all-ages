#!/usr/bin/env python3
"""
Render Mermaid diagrams to crisp 2x Retina dark-card PNGs using local Chrome.
Works seamlessly on Dark Mode, Light Mode, GitHub Mobile, and Antigravity.

Usage:
  python3 scripts/render_mermaid.py input.mmd output.png
  python3 scripts/render_mermaid.py --batch manifest.json
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    shutil.which("google-chrome"),
    shutil.which("chromium"),
]

MERMAID_CDN = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"
MERMAID_CACHE = Path(tempfile.gettempdir()) / "mermaid_v11.min.js"


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if c and os.path.exists(c):
            return c
    raise RuntimeError("Google Chrome / Chromium not found. Please install Chrome.")


def ensure_mermaid_js() -> str:
    if not MERMAID_CACHE.exists() or MERMAID_CACHE.stat().st_size < 100_000:
        req = urllib.request.Request(MERMAID_CDN, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            MERMAID_CACHE.write_bytes(resp.read())
    return MERMAID_CACHE.read_text(encoding="utf-8")


def build_html(mermaid_code: str, mermaid_js: str) -> str:
    escaped = json.dumps(mermaid_code)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    background: #0f172a;
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", "Microsoft YaHei", sans-serif;
    overflow: hidden;
  }}
  #wrap {{
    display: inline-block;
    padding: 28px 32px;
    background: #0f172a;
  }}
  .mermaid svg {{
    display: block;
    max-width: none !important;
  }}
  .mermaid .cluster rect {{
    fill: #1e293b !important;
    stroke: #475569 !important;
    rx: 10px;
    ry: 10px;
  }}
  .mermaid .cluster-label span, .mermaid .cluster-label p {{
    color: #cbd5e1 !important;
    font-weight: 600 !important;
  }}
  .mermaid .edgeLabel foreignObject {{
    overflow: visible !important;
  }}
</style>
</head>
<body>
<div id="wrap"><div id="diagram" class="mermaid"></div></div>
<div id="meta" style="display:none"></div>
<script>{mermaid_js}</script>
<script>
  mermaid.initialize({{
    startOnLoad: false,
    theme: "dark",
    securityLevel: "loose",
    themeVariables: {{
      darkMode: true,
      background: "#0f172a",
      primaryColor: "#1e293b",
      primaryTextColor: "#f8fafc",
      primaryBorderColor: "#64748b",
      lineColor: "#94a3b8",
      edgeLabelBackground: "#1e293b",
      secondaryColor: "#334155",
      tertiaryColor: "#1e293b",
      fontFamily: '-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif',
      fontSize: "14px"
    }},
    flowchart: {{
      htmlLabels: true,
      useMaxWidth: false,
      curve: "basis",
      nodeSpacing: 44,
      rankSpacing: 56,
      padding: 16,
      wrappingWidth: 340
    }}
  }});

  (async () => {{
    try {{
      const code = {escaped};
      const {{ svg }} = await mermaid.render("mmd-svg", code);
      document.getElementById("diagram").innerHTML = svg;
      await new Promise(r => setTimeout(r, 150));
      const wrap = document.getElementById("wrap");
      const rect = wrap.getBoundingClientRect();
      const w = Math.ceil(rect.width) + 4;
      const h = Math.ceil(rect.height) + 4;
      document.getElementById("meta").textContent = "SIZE:" + w + "x" + h;
    }} catch (err) {{
      document.getElementById("meta").textContent = "ERROR:" + err.message;
    }}
  }})();
</script>
</body>
</html>"""


def render_one(mermaid_code: str, out_png: Path, chrome: str, mermaid_js: str) -> None:
    out_png.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(build_html(mermaid_code, mermaid_js))
        html_path = Path(f.name)

    try:
        url = html_path.as_uri()
        cmd_measure = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--window-size=2400,2400",
            "--virtual-time-budget=4000",
            "--dump-dom",
            url,
        ]
        res = subprocess.run(cmd_measure, capture_output=True, text=True, check=True)
        m = re.search(r"SIZE:(\d+)x(\d+)", res.stdout)
        if not m:
            err = re.search(r"ERROR:([^<]+)", res.stdout)
            raise RuntimeError(f"Mermaid render failed for {out_png}: {err.group(1) if err else 'unknown error'}")
        w, h = int(m.group(1)), int(m.group(2))

        cmd_shot = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            f"--window-size={w},{h}",
            "--virtual-time-budget=4000",
            f"--screenshot={out_png.resolve()}",
            url,
        ]
        subprocess.run(cmd_shot, capture_output=True, text=True, check=True)
        print(f"OK {out_png} ({w}x{h} @2x -> {out_png.stat().st_size // 1024} KB)")
    finally:
        html_path.unlink(missing_ok=True)


def main():
    if len(sys.argv) < 3:
        print("Usage: render_mermaid.py <input.mmd> <output.png> | --batch <manifest.json>")
        sys.exit(1)

    chrome = find_chrome()
    mermaid_js = ensure_mermaid_js()

    if sys.argv[1] == "--batch":
        manifest = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        for item in manifest:
            render_one(item["code"], Path(item["output"]), chrome, mermaid_js)
    else:
        code = Path(sys.argv[1]).read_text(encoding="utf-8")
        render_one(code, Path(sys.argv[2]), chrome, mermaid_js)


if __name__ == "__main__":
    main()
