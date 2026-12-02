"""Generates the animated SVGs used by the README (EN + PT versions)."""
import math
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
FONT = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "Consolas, Menlo, monospace"

# ---------------------------------------------------------------- banner
BANNER_TXT = {
    "en": dict(
        title="Steam Game Success Predictor", tsize=42,
        sub="Will a game be well reviewed? Machine Learning + LangChain on the Steam catalog",
        labels=["Games", "Data", "ML Model", "Prediction"],
        verdict="Very Positive",
    ),
    "pt": dict(
        title="Previsão de Sucesso de Jogos na Steam", tsize=36,
        sub="O jogo será bem avaliado? Machine Learning + LangChain no catálogo da Steam",
        labels=["Jogos", "Dados", "Modelo ML", "Previsão"],
        verdict="Muito Positivo",
    ),
}


def banner(lang):
    t = BANNER_TXT[lang]
    W, H = 900, 300
    cy = 205  # baseline of the story row

    # background floating pixels (squares, like game pixels)
    pixels = []
    for x, y, s, d, c in [(40, 40, 6, 9, "#66c0f4"), (120, 250, 4, 11, "#a4d007"),
                          (250, 30, 5, 13, "#db61a2"), (640, 40, 6, 10, "#f0883e"),
                          (860, 60, 4, 8, "#66c0f4"), (820, 270, 5, 12, "#a4d007"),
                          (470, 280, 4, 9, "#8957e5"), (20, 160, 5, 10, "#3fb950")]:
        pixels.append(
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{c}" opacity="0.4">'
            f'<animate attributeName="y" values="{y};{y - 20};{y}" dur="{d}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.15;0.6;0.15" dur="{d / 2}s" repeatCount="indefinite"/></rect>'
        )

    # ---- 1. GAMES: gamepad + spinning coins
    gx = 130
    gamepad = f'''
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="2.5s" repeatCount="indefinite"/>
      <circle cx="{gx - 42}" cy="{cy + 14}" r="24" fill="#2a475e"/>
      <circle cx="{gx + 42}" cy="{cy + 14}" r="24" fill="#2a475e"/>
      <rect x="{gx - 62}" y="{cy - 28}" width="124" height="52" rx="24" fill="#2a475e" stroke="#66c0f4" stroke-width="2"/>
      <rect x="{gx - 46}" y="{cy - 6}" width="22" height="7" rx="1.5" fill="#c7d5e0"/>
      <rect x="{gx - 38.5}" y="{cy - 13.5}" width="7" height="22" rx="1.5" fill="#c7d5e0"/>
      <circle cx="{gx + 36}" cy="{cy - 12}" r="5" fill="#3fb950"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
      <circle cx="{gx + 47}" cy="{cy - 2}" r="5" fill="#db61a2"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" begin="0.4s" repeatCount="indefinite"/></circle>
      <circle cx="{gx + 36}" cy="{cy + 8}" r="5" fill="#66c0f4"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" begin="0.8s" repeatCount="indefinite"/></circle>
      <circle cx="{gx + 25}" cy="{cy - 2}" r="5" fill="#f0883e"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" begin="1.2s" repeatCount="indefinite"/></circle>
      <rect x="{gx - 10}" y="{cy - 14}" width="8" height="4" rx="2" fill="#8b949e"/>
      <rect x="{gx + 3}" y="{cy - 14}" width="8" height="4" rx="2" fill="#8b949e"/>
    </g>'''
    coins = []
    for i, (dx, begin) in enumerate([(-30, 0), (5, 0.9), (35, 1.8)]):
        coins.append(f'''
    <g opacity="0">
      <animate attributeName="opacity" values="0;1;0" dur="2.7s" begin="{begin}s" repeatCount="indefinite"/>
      <ellipse cx="{gx + dx}" cy="{cy - 40}" rx="8" ry="8" fill="#f2c94c" stroke="#d29922" stroke-width="2">
        <animate attributeName="rx" values="8;1;8" dur="0.9s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="{cy - 38};{cy - 72}" dur="2.7s" begin="{begin}s" repeatCount="indefinite"/>
      </ellipse>
    </g>''')

    # ---- 2. DATA: database cylinder with rows lighting up + rising bits
    dx_ = 340
    rows = []
    for i in range(3):
        y = cy - 14 + i * 16
        rows.append(
            f'<path d="M{dx_ - 34},{y} Q{dx_},{y + 10} {dx_ + 34},{y}" fill="none" stroke="#8957e5" stroke-width="2" opacity="0.4">'
            f'<animate attributeName="opacity" values="0.4;1;0.4" dur="1.8s" begin="{i * 0.3}s" repeatCount="indefinite"/></path>'
        )
    bits = []
    for i, (bx, ch) in enumerate([(-22, "1"), (0, "0"), (22, "1"), (-11, "0"), (11, "1")]):
        b = i * 0.5
        bits.append(
            f'<text x="{dx_ + bx}" y="{cy - 40}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#8957e5" opacity="0">{ch}'
            f'<animate attributeName="y" values="{cy - 36};{cy - 76}" dur="2.5s" begin="{b}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;0" dur="2.5s" begin="{b}s" repeatCount="indefinite"/></text>'
        )
    database = f'''
    <g>
      <rect x="{dx_ - 34}" y="{cy - 28}" width="68" height="60" fill="#1b2838" stroke="#8957e5" stroke-width="2"/>
      <ellipse cx="{dx_}" cy="{cy + 32}" rx="34" ry="10" fill="#1b2838" stroke="#8957e5" stroke-width="2"/>
      <rect x="{dx_ - 33}" y="{cy + 20}" width="66" height="12" fill="#1b2838"/>
      {''.join(rows)}
      <ellipse cx="{dx_}" cy="{cy - 28}" rx="34" ry="10" fill="#2a1f45" stroke="#8957e5" stroke-width="2"/>
      <text x="{dx_}" y="{cy - 24}" text-anchor="middle" font-family="{MONO}" font-size="9" fill="#c7d5e0">games.csv</text>
    </g>
    {''.join(bits)}'''

    # ---- 3. ML MODEL: small neural network with pulses travelling layer by layer
    nx = 560
    layers = [[-30, 0, 30], [-36, -12, 12, 36], [-15, 15]]
    xs = [nx - 45, nx, nx + 45]
    edges, nodes = [], []
    for li in range(2):
        for ya in layers[li]:
            for yb in layers[li + 1]:
                edges.append(
                    f'<line x1="{xs[li]}" y1="{cy + ya}" x2="{xs[li + 1]}" y2="{cy + yb}" stroke="#f0883e" stroke-width="1" opacity="0.25">'
                    f'<animate attributeName="opacity" values="0.15;0.7;0.15" dur="2.1s" begin="{li * 0.7}s" repeatCount="indefinite"/></line>'
                )
    for li, ys in enumerate(layers):
        for y in ys:
            nodes.append(
                f'<circle cx="{xs[li]}" cy="{cy + y}" r="7" fill="#1b2838" stroke="#f0883e" stroke-width="2">'
                f'<animate attributeName="fill" values="#1b2838;#f0883e;#1b2838" dur="2.1s" begin="{li * 0.7}s" repeatCount="indefinite"/></circle>'
            )
    network = f'<g>{"".join(edges)}{"".join(nodes)}</g>'

    # ---- 4. PREDICTION: gauge with oscillating needle + verdict
    px = 770
    gy = cy + 18
    gauge = f'''
    <g>
      <path d="M{px - 50},{gy} A50,50 0 0,1 {px + 50},{gy}" fill="none" stroke="#21262d" stroke-width="12" stroke-linecap="round"/>
      <path d="M{px - 50},{gy} A50,50 0 0,1 {px + 50},{gy}" fill="none" stroke="url(#gauge)" stroke-width="12" stroke-linecap="round"
            stroke-dasharray="158" stroke-dashoffset="158">
        <animate attributeName="stroke-dashoffset" values="158;30;45;30" keyTimes="0;0.5;0.75;1" dur="4s" repeatCount="indefinite"/>
      </path>
      <g transform="translate({px},{gy})">
        <line x1="0" y1="0" x2="0" y2="-40" stroke="#e6edf3" stroke-width="3" stroke-linecap="round">
          <animateTransform attributeName="transform" type="rotate" values="-90;55;40;55" keyTimes="0;0.5;0.75;1" dur="4s" repeatCount="indefinite"/>
        </line>
        <circle r="6" fill="#e6edf3"/>
      </g>
      <text x="{px}" y="{gy - 62}" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#a4d007">{t["verdict"]}
        <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.45;0.55;1" dur="4s" repeatCount="indefinite"/>
      </text>
    </g>'''

    # ---- flow between stations
    flow = []
    for i, (x1, x2, c) in enumerate([(205, 295, "#66c0f4"), (385, 500, "#8957e5"), (620, 705, "#f0883e")]):
        flow.append(f'<line x1="{x1}" y1="{cy}" x2="{x2}" y2="{cy}" stroke="#30363d" stroke-width="2" stroke-dasharray="4 6"/>')
        flow.append(f'<path d="M{x2 - 6},{cy - 5} L{x2},{cy} L{x2 - 6},{cy + 5}" fill="none" stroke="#30363d" stroke-width="2"/>')
        for k in range(2):
            flow.append(
                f'<rect width="6" height="6" y="-3" x="-3" fill="{c}"><animateMotion dur="1.6s" begin="{i * 0.4 + k * 0.8}s" '
                f'repeatCount="indefinite" path="M{x1},{cy} L{x2},{cy}"/></rect>'
            )

    labels = "".join(
        f'<text x="{x}" y="{H - 18}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#8b949e">{lab}</text>'
        for x, lab in zip([gx, dx_, nx, px], t["labels"])
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{t["title"]}">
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
    <linearGradient id="gauge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#da3633"/>
      <stop offset="50%" stop-color="#d29922"/>
      <stop offset="100%" stop-color="#a4d007"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#fff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#fff" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clip"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <g stroke="#66c0f4" stroke-opacity="0.05">
      {''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W, 45))}
      {''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H, 45))}
    </g>
    <rect x="-300" y="0" width="300" height="{H}" fill="url(#shine)">
      <animate attributeName="x" values="-300;{W}" dur="5s" repeatCount="indefinite"/>
    </rect>
    {''.join(pixels)}
    <text x="{W / 2}" y="62" text-anchor="middle" font-family="{FONT}" font-size="{t["tsize"]}" font-weight="700" fill="url(#txt)">{t["title"]}</text>
    <text x="{W / 2}" y="96" text-anchor="middle" font-family="{FONT}" font-size="16" fill="#c7d5e0" opacity="0">{t["sub"]}
      <animate attributeName="opacity" from="0" to="1" begin="0.4s" dur="1.2s" fill="freeze"/>
    </text>
    {''.join(flow)}
    {gamepad}
    {''.join(coins)}
    {database}
    {network}
    {gauge}
    {labels}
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
