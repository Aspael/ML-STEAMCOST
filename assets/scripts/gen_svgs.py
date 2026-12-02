"""Generates the animated SVGs used by the README (EN + PT versions)."""
import math
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
FONT = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "Consolas, Menlo, monospace"

# ---------------------------------------------------------------- banner
def banner(lang):
    sub = {
        "en": "Predicting game success on Steam with Machine Learning and LangChain",
        "pt": "Prevendo o sucesso de jogos na Steam com Machine Learning e LangChain",
    }[lang]
    tag = "CRISP-DM  ·  Cookiecutter Data Science  ·  Python"
    dots = []
    for i, (x, y, r, d) in enumerate(
        [(70, 40, 3, 9), (150, 170, 2, 11), (240, 60, 2, 13), (680, 50, 3, 10),
         (760, 160, 2, 8), (840, 90, 3, 12), (600, 190, 2, 9), (330, 190, 2, 10)]
    ):
        dots.append(
            f'<circle cx="{x}" cy="{y}" r="{r}"><animate attributeName="cy" '
            f'values="{y};{220 - y};{y}" dur="{d}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.2;0.8;0.2" dur="{d / 2}s" '
            f'repeatCount="indefinite"/></circle>'
        )
    # network lines between some nodes
    bars = []
    for i, (h1, h2) in enumerate([(20, 45), (35, 15), (28, 52), (15, 38), (40, 22)]):
        x = i * 14
        bars.append(
            f'<rect x="{x}" width="10" y="-{h1}" height="{h1}" rx="2">'
            f'<animate attributeName="height" values="{h1};{h2};{h1}" dur="2.4s" begin="{i*0.2}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="-{h1};-{h2};-{h1}" dur="2.4s" begin="{i*0.2}s" repeatCount="indefinite"/></rect>'
        )
    # line chart that draws itself
    pts = "0,40 20,30 40,34 60,18 80,22 100,6"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="230" viewBox="0 0 900 230" role="img" aria-label="steam_ML">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b1622"/>
      <stop offset="55%" stop-color="#1b2838"/>
      <stop offset="100%" stop-color="#2a475e"/>
    </linearGradient>
    <linearGradient id="txt" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#66c0f4"><animate attributeName="stop-color" values="#66c0f4;#a4d007;#66c0f4" dur="6s" repeatCount="indefinite"/></stop>
      <stop offset="100%" stop-color="#c7d5e0"><animate attributeName="stop-color" values="#c7d5e0;#66c0f4;#c7d5e0" dur="6s" repeatCount="indefinite"/></stop>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#fff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#fff" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clip"><rect width="900" height="230" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="900" height="230" fill="url(#bg)"/>
    <!-- grid -->
    <g stroke="#66c0f4" stroke-opacity="0.06">
      {''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="230"/>' for x in range(0, 900, 45))}
      {''.join(f'<line x1="0" y1="{y}" x2="900" y2="{y}"/>' for y in range(0, 230, 46))}
    </g>
    <!-- light sweep -->
    <rect x="-300" y="0" width="300" height="230" fill="url(#shine)">
      <animate attributeName="x" values="-300;900" dur="5s" repeatCount="indefinite"/>
    </rect>
    <g fill="#66c0f4">{''.join(dots)}</g>
    <g transform="translate(60,165)" fill="#a4d007" opacity="0.85">{''.join(bars)}</g>
    <g transform="translate(750,140)">
      <polyline points="{pts}" fill="none" stroke="#66c0f4" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"
                stroke-dasharray="140" stroke-dashoffset="140">
        <animate attributeName="stroke-dashoffset" values="140;0;0;140" keyTimes="0;0.4;0.8;1" dur="4s" repeatCount="indefinite"/>
      </polyline>
      <circle r="4" fill="#a4d007"><animateMotion dur="4s" repeatCount="indefinite" keyPoints="0;1;1;0" keyTimes="0;0.4;0.8;1" calcMode="linear" path="M0,40 L20,30 L40,34 L60,18 L80,22 L100,6"/></circle>
    </g>
    <text x="450" y="108" text-anchor="middle" font-family="{FONT}" font-size="60" font-weight="700" fill="url(#txt)">steam_ML</text>
    <text x="450" y="150" text-anchor="middle" font-family="{FONT}" font-size="18" fill="#c7d5e0" opacity="0">{sub}
      <animate attributeName="opacity" from="0" to="1" begin="0.4s" dur="1.2s" fill="freeze"/>
    </text>
    <text x="450" y="185" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#66c0f4" opacity="0">{tag}
      <animate attributeName="opacity" from="0" to="0.9" begin="1.2s" dur="1.2s" fill="freeze"/>
    </text>
  </g>
</svg>
'''

# ---------------------------------------------------------------- CRISP-DM cycle
STAGES = {
    "en": [("Business", "Understanding"), ("Data", "Understanding"), ("Data", "Preparation"),
           ("Modeling", ""), ("Evaluation", ""), ("Deployment", "")],
    "pt": [("Entendimento", "do Negócio"), ("Entendimento", "dos Dados"), ("Preparação", "dos Dados"),
           ("Modelagem", ""), ("Avaliação", ""), ("Implantação", "")],
}
COLORS = ["#1f6feb", "#8957e5", "#db61a2", "#f0883e", "#d29922", "#3fb950"]


def crisp(lang):
    cx = cy = 310
    R = 210
    step = 6 / 6  # seconds per stage, 6s loop
    nodes = []
    for i, ((l1, l2), color) in enumerate(zip(STAGES[lang], COLORS)):
        a = math.radians(-90 + i * 60)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        t1 = f'<text x="{x:.0f}" y="{y + (14 if l2 else 20):.0f}" font-size="12" fill="#fff">{l1}</text>'
        t2 = f'<text x="{x:.0f}" y="{y + 28:.0f}" font-size="12" fill="#fff">{l2}</text>' if l2 else ""
        begin = f"{i * step}s"
        nodes.append(f'''
    <g opacity="0.45">
      <animate attributeName="opacity" values="0.45;1;1;0.45;0.45" keyTimes="0;0.04;0.14;0.18;1" dur="6s" begin="{begin}" repeatCount="indefinite"/>
      <circle cx="{x:.0f}" cy="{y:.0f}" r="56" fill="none" stroke="{color}" stroke-width="2" opacity="0">
        <animate attributeName="r" values="56;72" dur="1s" begin="{begin}" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.8;0" dur="1s" begin="{begin}" repeatCount="indefinite"/>
      </circle>
      <circle cx="{x:.0f}" cy="{y:.0f}" r="54" fill="{color}"/>
      <text x="{x:.0f}" y="{y - 8:.0f}" font-size="22" font-weight="700" fill="#fff">{i + 1}</text>
      {t1}{t2}
    </g>''')
    center = {"en": ("DATA", "Steam Games"), "pt": ("DADOS", "Steam Games")}[lang]
    caption = "CRISP-DM  ·  Cross-Industry Standard Process for Data Mining"
    # arrowheads around the ring (between nodes)
    arrows = []
    for i in range(6):
        a = -90 + i * 60 + 30
        arrows.append(
            f'<path d="M-7,-6 L5,0 L-7,6" fill="none" stroke="#8b949e" stroke-width="2.5" '
            f'transform="translate({cx + R * math.cos(math.radians(a)):.1f},{cy + R * math.sin(math.radians(a)):.1f}) rotate({a + 90})"/>'
        )
    ring = f"M{cx},{cy - R} A{R},{R} 0 1,1 {cx - 0.01},{cy - R}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="620" height="630" viewBox="0 0 620 630" role="img" aria-label="CRISP-DM">
  <rect width="620" height="630" rx="20" fill="#0d1117"/>
  <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#30363d" stroke-width="3" stroke-dasharray="6 8">
    <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="40s" repeatCount="indefinite"/>
  </circle>
  {''.join(arrows)}
  <!-- travelling comet -->
  <g>
    <circle r="7" fill="#66c0f4"><animateMotion dur="6s" repeatCount="indefinite" path="{ring}"/></circle>
    <circle r="14" fill="#66c0f4" opacity="0.25"><animateMotion dur="6s" repeatCount="indefinite" path="{ring}"/></circle>
  </g>
  <!-- inner rotating ring -->
  <circle cx="{cx}" cy="{cy}" r="100" fill="none" stroke="#a4d007" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="20 14">
    <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="18s" repeatCount="indefinite"/>
  </circle>
  <circle cx="{cx}" cy="{cy}" r="70" fill="#161b22" stroke="#a4d007" stroke-width="2">
    <animate attributeName="r" values="68;74;68" dur="3s" repeatCount="indefinite"/>
  </circle>
  <text x="{cx}" y="{cy - 3}" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="700" fill="#a4d007">{center[0]}</text>
  <text x="{cx}" y="{cy + 22}" text-anchor="middle" font-family="{FONT}" font-size="13" fill="#8b949e">{center[1]}</text>
  <g font-family="{FONT}" text-anchor="middle">{''.join(nodes)}
  </g>
  <text x="{cx}" y="608" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#8b949e">{caption}</text>
</svg>
'''

# ---------------------------------------------------------------- data pipeline
def pipeline(lang):
    L = {
        "en": ["Kaggle", "data/raw", "data/interim", "data/processed", "models/", "LangChain"],
        "pt": ["Kaggle", "data/raw", "data/interim", "data/processed", "models/", "LangChain"],
    }[lang]
    sub = {
        "en": ["source", "immutable", "cleaned", "features", "trained", "agent"],
        "pt": ["fonte", "imutável", "limpo", "features", "treinado", "agente"],
    }[lang]
    w, gap, y = 120, 28, 60
    boxes, links = [], []
    for i, (name, s) in enumerate(zip(L, sub)):
        x = 20 + i * (w + gap)
        c = COLORS[i]
        boxes.append(f'''
    <g>
      <rect x="{x}" y="{y}" width="{w}" height="64" rx="10" fill="#161b22" stroke="{c}" stroke-width="2"/>
      <rect x="{x}" y="{y}" width="{w}" height="64" rx="10" fill="{c}" opacity="0">
        <animate attributeName="opacity" values="0;0.35;0" dur="6s" begin="{i}s" repeatCount="indefinite" keyTimes="0;0.08;0.2" calcMode="linear"/>
      </rect>
      <text x="{x + w/2}" y="{y + 30}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="#e6edf3">{name}</text>
      <text x="{x + w/2}" y="{y + 50}" text-anchor="middle" font-family="{FONT}" font-size="11" fill="#8b949e">{s}</text>
    </g>''')
        if i < len(L) - 1:
            x1, x2 = x + w, x + w + gap
            links.append(
                f'<line x1="{x1}" y1="{y+32}" x2="{x2}" y2="{y+32}" stroke="#30363d" stroke-width="2"/>'
                f'<circle r="4" fill="{c}"><animateMotion dur="1s" begin="{i}s" repeatCount="indefinite" '
                f'path="M{x1},{y+32} L{x2},{y+32}"/></circle>'
            )
    W = 20 + len(L) * (w + gap) - gap + 20
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="180" viewBox="0 0 {W} 180" role="img" aria-label="pipeline">
  <rect width="{W}" height="180" rx="16" fill="#0d1117"/>
  {''.join(links)}
  {''.join(boxes)}
  <rect x="20" y="150" width="{W-40}" height="4" rx="2" fill="#21262d"/>
  <rect x="20" y="150" width="0" height="4" rx="2" fill="#66c0f4">
    <animate attributeName="width" values="0;{W-40}" dur="6s" repeatCount="indefinite"/>
  </rect>
</svg>
'''

# ---------------------------------------------------------------- LangChain agent flow
def langchain(lang):
    t = {
        "en": dict(user="User", q="question", a="answer", agent="LangChain Agent", llm="LLM",
                   df="DataFrame", dfs="Steam Games", ml="ML Model", mls="scikit-learn",
                   vs="Vector Store", vss="game descriptions"),
        "pt": dict(user="Usuário", q="pergunta", a="resposta", agent="Agente LangChain", llm="LLM",
                   df="DataFrame", dfs="Steam Games", ml="Modelo ML", mls="scikit-learn",
                   vs="Vector Store", vss="descrições dos jogos"),
    }[lang]
    ax, ay = 400, 160
    tools = [(700, 60, "#8957e5", t["df"], t["dfs"]), (700, 160, "#f0883e", t["ml"], t["mls"]),
             (700, 260, "#3fb950", t["vs"], t["vss"])]
    tool_svg = []
    for i, (x, y, c, a, b) in enumerate(tools):
        tool_svg.append(f'''
    <path d="M{ax+90},{ay} C{ax+170},{ay} {x-170},{y} {x-80},{y}" fill="none" stroke="#30363d" stroke-width="2"/>
    <circle r="5" fill="{c}"><animateMotion dur="3s" begin="{1+i*0.3}s" repeatCount="indefinite" keyPoints="0;1;0" keyTimes="0;0.5;1" calcMode="linear"
      path="M{ax+90},{ay} C{ax+170},{ay} {x-170},{y} {x-80},{y}"/></circle>
    <rect x="{x-80}" y="{y-32}" width="170" height="64" rx="10" fill="#161b22" stroke="{c}" stroke-width="2"/>
    <text x="{x+5}" y="{y-4}" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="#e6edf3">{a}</text>
    <text x="{x+5}" y="{y+16}" text-anchor="middle" font-family="{FONT}" font-size="11" fill="#8b949e">{b}</text>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="320" viewBox="0 0 900 320" role="img" aria-label="LangChain">
  <rect width="900" height="320" rx="16" fill="#0d1117"/>
  <!-- user -->
  <circle cx="90" cy="{ay}" r="46" fill="#161b22" stroke="#66c0f4" stroke-width="2"/>
  <circle cx="90" cy="{ay-12}" r="12" fill="#66c0f4"/>
  <path d="M68,{ay+22} Q90,{ay-4} 112,{ay+22}" fill="#66c0f4"/>
  <text x="90" y="{ay+70}" text-anchor="middle" font-family="{FONT}" font-size="13" fill="#e6edf3">{t["user"]}</text>
  <!-- question / answer lanes -->
  <path id="q" d="M140,{ay-14} L308,{ay-14}" stroke="#30363d" stroke-width="2"/>
  <path d="M308,{ay+14} L140,{ay+14}" stroke="#30363d" stroke-width="2"/>
  <circle r="5" fill="#66c0f4"><animateMotion dur="3s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;0.33;1" calcMode="linear" path="M140,{ay-14} L308,{ay-14}"/></circle>
  <circle r="5" fill="#a4d007"><animateMotion dur="3s" repeatCount="indefinite" keyPoints="0;0;1" keyTimes="0;0.66;1" calcMode="linear" path="M308,{ay+14} L140,{ay+14}"/></circle>
  <text x="224" y="{ay-24}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#66c0f4">{t["q"]}</text>
  <text x="224" y="{ay+34}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#a4d007">{t["a"]}</text>
  <!-- agent -->
  <g>
    <rect x="{ax-90}" y="{ay-55}" width="180" height="110" rx="14" fill="#161b22" stroke="#1c8c76" stroke-width="2.5"/>
    <rect x="{ax-90}" y="{ay-55}" width="180" height="110" rx="14" fill="none" stroke="#1c8c76" stroke-width="2" opacity="0">
      <animate attributeName="opacity" values="0.8;0" dur="1.5s" repeatCount="indefinite"/>
      <animateTransform attributeName="transform" type="scale" values="1;1.08" dur="1.5s" additive="sum" repeatCount="indefinite"/>
    </rect>
    <text x="{ax}" y="{ay-10}" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#e6edf3">{t["agent"]}</text>
    <text x="{ax}" y="{ay+14}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#1c8c76">tools · RAG · prompts</text>
    <g transform="translate({ax-18},{ay+32})" fill="#1c8c76">
      <circle cx="0" r="4"><animate attributeName="opacity" values="0.2;1;0.2" dur="1.2s" repeatCount="indefinite"/></circle>
      <circle cx="18" r="4"><animate attributeName="opacity" values="0.2;1;0.2" dur="1.2s" begin="0.2s" repeatCount="indefinite"/></circle>
      <circle cx="36" r="4"><animate attributeName="opacity" values="0.2;1;0.2" dur="1.2s" begin="0.4s" repeatCount="indefinite"/></circle>
    </g>
  </g>
  {''.join(tool_svg)}
</svg>
'''

# ---------------------------------------------------------------- animated divider
def divider():
    return '''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="12" viewBox="0 0 900 12" preserveAspectRatio="none">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#1b2838"/>
      <stop offset="50%" stop-color="#66c0f4"/>
      <stop offset="100%" stop-color="#1b2838"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0" dur="4s" repeatCount="indefinite"/>
    </linearGradient>
  </defs>
  <rect y="4" width="900" height="4" rx="2" fill="#1b2838"/>
  <rect y="4" width="900" height="4" rx="2" fill="url(#g)"/>
</svg>
'''


OUT.mkdir(parents=True, exist_ok=True)
for lang in ("en", "pt"):
    (OUT / f"banner-{lang}.svg").write_text(banner(lang), encoding="utf-8")
    (OUT / f"crisp-dm-{lang}.svg").write_text(crisp(lang), encoding="utf-8")
    (OUT / f"pipeline-{lang}.svg").write_text(pipeline(lang), encoding="utf-8")
    (OUT / f"langchain-{lang}.svg").write_text(langchain(lang), encoding="utf-8")
(OUT / "divider.svg").write_text(divider(), encoding="utf-8")
print("ok")
