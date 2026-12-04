import json
import os
import urllib.request

USER = "sivan73"

THEMES = {
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "pill": "#eaeef2",
        "border": "#d0d7de",
        "grid": "#eaeef2",
        "ink": "#0d1117",
        "sub": "#57606a",
        "muted": "#6e7781",
        "accent": "#0969da",
        "mint": "#1a7f37",
        "amber": "#9a6700",
    },
    "dark": {
        "bg": "#0d1117",
        "card": "#161b22",
        "pill": "#21262d",
        "border": "#30363d",
        "grid": "#1b2028",
        "ink": "#f0f6fc",
        "sub": "#8b949e",
        "muted": "#6e7681",
        "accent": "#00D9F5",
        "mint": "#00F5A0",
        "amber": "#FFB800",
    },
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def fetch_gh(user):
    headers = {"User-Agent": "sivan73-readme-builder", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        req = urllib.request.Request(f"https://api.github.com/users/{user}", headers=headers)
        with urllib.request.urlopen(req, timeout=8) as r:
            u = json.loads(r.read().decode())
        req_r = urllib.request.Request(
            f"https://api.github.com/users/{user}/repos?per_page=100&type=owner", headers=headers
        )
        with urllib.request.urlopen(req_r, timeout=8) as r:
            repos = json.loads(r.read().decode())
        stars = sum(x.get("stargazers_count", 0) for x in repos if not x.get("fork"))
        langs = {}
        for x in repos:
            lg = x.get("language")
            if lg and not x.get("fork"):
                langs[lg] = langs.get(lg, 0) + 1
        top = sorted(langs.items(), key=lambda kv: kv[1], reverse=True)[:5]
        return {
            "repos": u.get("public_repos", 18),
            "followers": u.get("followers", 12),
            "stars": stars,
            "langs": top or [("Python", 9), ("C++", 5), ("TypeScript", 4), ("JavaScript", 3)],
        }
    except Exception:
        return {
            "repos": 18,
            "followers": 12,
            "stars": 15,
            "langs": [("Python", 9), ("C++", 5), ("TypeScript", 4), ("JavaScript", 3)],
        }


def svg_wrap(h, body, t):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {h}" width="100%">'
        f"<defs>"
        f'<pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1" fill="{t["grid"]}"/>'
        f"</pattern>"
        f"<style>"
        f"@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}"
        f"@keyframes dash{{to{{stroke-dashoffset:-24}}}}"
        f".p{{animation:pulse 2.4s ease-in-out infinite}}"
        f".f{{stroke-dasharray:4 4;animation:dash 1.4s linear infinite}}"
        f"</style>"
        f"</defs>"
        f"{body}"
        f"</svg>"
    )


def render_header(t):
    body = (
        f'<rect x="1" y="1" width="1198" height="218" rx="12" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.2"/>'
        f'<rect x="2" y="2" width="1196" height="216" rx="11" fill="url(#g)"/>'
        f'<rect x="36" y="28" width="290" height="26" rx="13" fill="{t["card"]}" stroke="{t["border"]}"/>'
        f'<circle cx="53" cy="41" r="4" fill="{t["mint"]}" class="p"/>'
        f'<text x="66" y="45" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="0.8">SDE · APPLIED AI · AIOT SYSTEMS</text>'
        f'<text x="1164" y="45" text-anchor="end" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="11">SYS.REV // 2026.12 · CHENNAI, IN</text>'
        f'<text x="36" y="112" fill="{t["ink"]}" font-family="{FONT_SANS}" font-size="46" font-weight="800" letter-spacing="-1">Sivanesan R R</text>'
        f'<text x="36" y="146" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="16">Building scalable backend services, applied ML inference pipelines, and deterministic embedded firmware.</text>'
        f'<line x1="36" y1="172" x2="1164" y2="172" stroke="{t["border"]}"/>'
        f'<text x="36" y="198" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12" font-weight="700">SRMIST B.TECH CSE (IOT) \'27</text>'
        f'<text x="255" y="198" fill="{t["sub"]}" font-family="{FONT_MONO}" font-size="12">·  VP, IoT Alliance &amp; Quality Club  ·  Ex-UROP Researcher  ·  Patent-Pending Edge AI</text>'
    )
    return svg_wrap(220, body, t)


def render_sec(num, title, tag, t):
    body = (
        f'<text x="4" y="28" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.2">{esc(num)}</text>'
        f'<text x="42" y="28" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="13" font-weight="700" letter-spacing="1.5">— {esc(title)}</text>'
        f'<line x1="250" y1="24" x2="1030" y2="24" stroke="{t["border"]}"/>'
        f'<text x="1196" y="28" text-anchor="end" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="11">{esc(tag)}</text>'
    )
    return svg_wrap(42, body, t)


def render_whoami(t):
    body = (
        f'<rect x="1" y="1" width="1198" height="146" rx="10" fill="{t["card"]}" stroke="{t["border"]}"/>'
        f'<text x="28" y="36" fill="{t["ink"]}" font-family="{FONT_SANS}" font-size="15" font-weight="600">Software engineer focused on distributed backends, full-stack web platforms, and production AI/ML—grounded in cyber-physical systems.</text>'
        f'<text x="28" y="64" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="14">I architect async Python and TypeScript services, dense vector retrieval and NLI verification engines, and relational data pipelines, connecting</text>'
        f'<text x="28" y="85" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="14">cloud control planes directly down to deterministic C++ and FreeRTOS firmware on microcontroller hardware.</text>'
        f'<line x1="28" y1="104" x2="1172" y2="104" stroke="{t["border"]}"/>'
        f'<text x="28" y="128" fill="{t["mint"]}" font-family="{FONT_MONO}" font-size="12" font-weight="700">PRIMARY:</text>'
        f'<text x="102" y="128" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="12">Backend &amp; Full-Stack SDE</text>'
        f'<text x="320" y="128" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12" font-weight="700">SECONDARY:</text>'
        f'<text x="410" y="128" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="12">Applied AI / NLP / XAI</text>'
        f'<text x="615" y="128" fill="{t["amber"]}" font-family="{FONT_MONO}" font-size="12" font-weight="700">DOMAIN EDGE:</text>'
        f'<text x="720" y="128" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="12">AIoT, RTOS &amp; Embedded Systems</text>'
    )
    return svg_wrap(148, body, t)


def render_ecosystem(t):
    cols = [
        ("01 // CLIENT & CONTROL PLANE", "Full-Stack & Data Layer", "Next.js · React · Node.js · PostgreSQL · Three.js", "REST APIs, dashboards, relational schemas & load interlocks", t["accent"]),
        ("02 // API & ML INFERENCE", "Async Backend & AI Layer", "FastAPI · BGE-M3 · Cross-Encoder NLI · Docker", "Async workers, dense vector search, Whisper STT & Pytest", t["mint"]),
        ("03 // EDGE & DETERMINISTIC", "AIoT & Firmware Layer", "ESP32-S3 · FreeRTOS · C++ · Raspberry Pi", "Dual-core task scheduling, 16-bit ADC & 63.2 ms inference", t["amber"]),
    ]
    parts = []
    for i, (k, title, stack, desc, c) in enumerate(cols):
        x = 1 + i * 408
        parts.append(
            f'<rect x="{x}" y="1" width="382" height="178" rx="10" fill="{t["card"]}" stroke="{t["border"]}"/>'
            f'<circle cx="{x+24}" cy="28" r="4" fill="{c}"/>'
            f'<text x="{x+36}" y="32" fill="{c}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(k)}</text>'
            f'<text x="{x+22}" y="66" fill="{t["ink"]}" font-family="{FONT_SANS}" font-size="18" font-weight="700">{esc(title)}</text>'
            f'<text x="{x+22}" y="96" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="12">{esc(stack)}</text>'
            f'<line x1="{x+22}" y1="116" x2="{x+360}" y2="116" stroke="{t["border"]}"/>'
            f'<text x="{x+22}" y="144" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="13">{esc(desc)}</text>'
        )
        if i < 2:
            lx = x + 382
            parts.append(f'<line x1="{lx}" y1="90" x2="{lx+26}" y2="90" stroke="{c}" stroke-width="2" class="f"/>')
    return svg_wrap(180, "".join(parts), t)


def render_projects(t):
    items = [
        ("FactGuard AI", "BACKEND · NLP · DOCKER", "Async audio transcription and claim-verification service orchestrating faster-whisper, spaCy, BAAI/bge-m3 retrieval, and Cross-Encoder NLI via FastAPI.", "FastAPI · Pytest · Docker", t["mint"]),
        ("Smart Campus Energy Orchestrator", "FULL-STACK · IOT · SQL", "Real-time campus power telemetry platform and automated hardware load-interlock system connecting ESP32 nodes to a Next.js and PostgreSQL stack.", "Next.js · Node.js · PostgreSQL", t["accent"]),
        ("Femura", "APPLIED ML · XAI · REACT", "Explainable PCOS risk screening web app using BalancedRandomForest and SMOTE with per-prediction SHAP and LIME feature attributions.", "scikit-learn · SHAP · React", t["mint"]),
        ("Breath-Based Intoxication Detector", "PATENT-PENDING · AIOT", "Dual-core FreeRTOS firmware on ESP32-S3 sampling MQ-3/7/135 and HX710B sensors via 16-bit ADS1115 with async Firebase telemetry.", "63.2 ms Inference · C++ · RTOS", t["amber"]),
        ("HomeLander", "ROBOTICS · SLAM · EDGE", "Autonomous indoor navigation rover fusing 9-DOF MPU-9250 IMU odometry with servo-swept ultrasonic ranging for real-time occupancy mapping.", "Raspberry Pi 3A+ · Python", t["amber"]),
        ("IoT Alliance Onboarding Portal", "WEB PLATFORM · 3D", "Centralized member-onboarding and club operations web portal built for SRMIST's student chapter with interactive 3D visuals.", "Node.js · REST · Three.js", t["accent"]),
    ]
    parts = []
    for idx, (name, tag, desc, foot, c) in enumerate(items):
        col, row = idx % 2, idx // 2
        x = 1 + col * 606
        y = 1 + row * 142
        parts.append(
            f'<rect x="{x}" y="{y}" width="592" height="130" rx="10" fill="{t["card"]}" stroke="{t["border"]}"/>'
            f'<text x="{x+22}" y="{y+30}" fill="{t["ink"]}" font-family="{FONT_SANS}" font-size="16" font-weight="700">{esc(name)}</text>'
            f'<text x="{x+570}" y="{y+30}" text-anchor="end" fill="{c}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(tag)}</text>'
            f'<text x="{x+22}" y="{y+58}" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="13">{esc(desc[:92])}</text>'
            f'<text x="{x+22}" y="{y+77}" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="13">{esc(desc[92:].lstrip())}</text>'
            f'<text x="{x+22}" y="{y+110}" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="11.5">{esc(foot)}</text>'
        )
    return svg_wrap(416, "".join(parts), t)


def render_telemetry(t):
    metrics = [
        ("63.2 ms", "EDGE INFERENCE LATENCY", t["mint"]),
        ("06", "END-TO-END SYSTEMS", t["accent"]),
        ("01", "PATENT-PENDING DEVICE", t["amber"]),
        ("2ND PLACE", "CODE2CAREER '26", t["mint"]),
        ("TOP 50", "SHINE HEALTHCARE '25", t["accent"]),
    ]
    parts = []
    for i, (val, lbl, c) in enumerate(metrics):
        x = 1 + i * 242
        parts.append(
            f'<rect x="{x}" y="1" width="230" height="96" rx="10" fill="{t["card"]}" stroke="{t["border"]}"/>'
            f'<text x="{x+115}" y="46" text-anchor="middle" fill="{c}" font-family="{FONT_MONO}" font-size="22" font-weight="800">{esc(val)}</text>'
            f'<text x="{x+115}" y="72" text-anchor="middle" fill="{t["sub"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600">{esc(lbl)}</text>'
        )
    return svg_wrap(98, "".join(parts), t)


def render_stats(gh, t):
    palette = [t["accent"], t["mint"], t["amber"], "#a371f7", "#f78166"]
    total = sum(v for _, v in gh["langs"]) or 1
    bar_x, bar_w = 520, 644
    cur = bar_x
    segs, legends = [], []
    for i, (lg, cnt) in enumerate(gh["langs"]):
        w = max(8, round(bar_w * (cnt / total)))
        if i == len(gh["langs"]) - 1:
            w = (bar_x + bar_w) - cur
        c = palette[i % len(palette)]
        segs.append(f'<rect x="{cur}" y="58" width="{w}" height="12" fill="{c}"/>')
        lx = bar_x + (i % 3) * 215
        ly = 98 + (i // 3) * 28
        pct = round(100 * cnt / total)
        legends.append(
            f'<circle cx="{lx+6}" cy="{ly-4}" r="4.5" fill="{c}"/>'
            f'<text x="{lx+18}" y="{ly}" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="12">{esc(lg)} ({pct}%)</text>'
        )
        cur += w
    body = (
        f'<rect x="1" y="1" width="1198" height="162" rx="10" fill="{t["card"]}" stroke="{t["border"]}"/>'
        f'<text x="28" y="34" fill="{t["sub"]}" font-family="{FONT_MONO}" font-size="11" font-weight="700">GITHUB TELEMETRY // @{esc(USER)}</text>'
        f'<text x="28" y="84" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="30" font-weight="800">{gh["repos"]}</text>'
        f'<text x="28" y="108" fill="{t["sub"]}" font-family="{FONT_MONO}" font-size="11">PUBLIC REPOS</text>'
        f'<text x="188" y="84" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="30" font-weight="800">{gh["stars"]}</text>'
        f'<text x="188" y="108" fill="{t["sub"]}" font-family="{FONT_MONO}" font-size="11">TOTAL STARS</text>'
        f'<text x="348" y="84" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="30" font-weight="800">{gh["followers"]}</text>'
        f'<text x="348" y="108" fill="{t["sub"]}" font-family="{FONT_MONO}" font-size="11">FOLLOWERS</text>'
        f'<line x1="486" y1="22" x2="486" y2="140" stroke="{t["border"]}"/>'
        f'<text x="520" y="34" fill="{t["sub"]}" font-family="{FONT_MONO}" font-size="11" font-weight="700">LANGUAGE DISTRIBUTION</text>'
        f'<clipPath id="bc"><rect x="{bar_x}" y="58" width="{bar_w}" height="12" rx="6"/></clipPath>'
        f'<g clip-path="url(#bc)">{"".join(segs)}</g>'
        f'{"".join(legends)}'
    )
    return svg_wrap(164, body, t)


def render_timeline(t):
    stops = [
        ("2023", "SRMIST CSE (IoT)", "Started B.Tech · 8.4 CGPA"),
        ("2024", "SRMKZILLA", "Editorial Associate Lead"),
        ("2025", "UROP & Q-Club", "IoT ETL & VP Leadership"),
        ("2026", "AIoT & Hackathons", "Patent Filing & Podiums"),
        ("2027", "Graduation", "SDE & Applied AI Roles"),
    ]
    parts = [
        f'<rect x="1" y="1" width="1198" height="136" rx="10" fill="{t["card"]}" stroke="{t["border"]}"/>',
        f'<line x1="110" y1="54" x2="1090" y2="54" stroke="{t["border"]}" stroke-width="2"/>',
    ]
    for i, (yr, h, sub) in enumerate(stops):
        cx = 110 + i * 245
        c = t["mint"] if i >= 3 else t["accent"]
        parts.append(
            f'<text x="{cx}" y="34" text-anchor="middle" fill="{c}" font-family="{FONT_MONO}" font-size="12" font-weight="700">{esc(yr)}</text>'
            f'<circle cx="{cx}" cy="54" r="6" fill="{t["bg"]}" stroke="{c}" stroke-width="2.5"/>'
            f'<text x="{cx}" y="84" text-anchor="middle" fill="{t["ink"]}" font-family="{FONT_SANS}" font-size="14" font-weight="700">{esc(h)}</text>'
            f'<text x="{cx}" y="106" text-anchor="middle" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="12">{esc(sub)}</text>'
        )
    return svg_wrap(138, "".join(parts), t)


def render_experience(t):
    roles = [
        ("Vice President", "IoT Alliance & Quality Club SRMIST", "DEC 2025 – PRESENT", "Club governance, Lean SOPs, technical workshops, and full-stack onboarding portal (Node.js, Three.js)."),
        ("Undergraduate Researcher", "SRMIST UROP · Environmental IoT", "JUL 2025 – JUL 2026", "Built modular Python ETL, data cleaning, and validation pipelines for IoT telemetry sensor arrays."),
        ("Associate Lead (Editorial)", "SRMKZILLA · Campus Tech Community", "NOV 2024 – FEB 2026", "Directed technical documentation, release communications, and cross-functional content workflows."),
    ]
    parts = []
    for i, (role, org, span, desc) in enumerate(roles):
        x = 1 + i * 408
        parts.append(
            f'<rect x="{x}" y="1" width="382" height="162" rx="10" fill="{t["card"]}" stroke="{t["border"]}"/>'
            f'<text x="{x+22}" y="28" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(span)}</text>'
            f'<text x="{x+22}" y="54" fill="{t["ink"]}" font-family="{FONT_SANS}" font-size="16" font-weight="700">{esc(role)}</text>'
            f'<text x="{x+22}" y="76" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="12.5" font-weight="600">{esc(org)}</text>'
            f'<line x1="{x+22}" y1="92" x2="{x+360}" y2="92" stroke="{t["border"]}"/>'
            f'<text x="{x+22}" y="116" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="12.5">{esc(desc[:54])}</text>'
            f'<text x="{x+22}" y="136" fill="{t["sub"]}" font-family="{FONT_SANS}" font-size="12.5">{esc(desc[54:].lstrip())}</text>'
        )
    return svg_wrap(164, "".join(parts), t)


def render_stack(t):
    rows = [
        ("01 // LANGUAGES", ["Python", "TypeScript", "JavaScript", "C++", "C", "SQL"], t["accent"]),
        ("02 // BACKEND & WEB", ["FastAPI", "Node.js", "Next.js", "React", "PostgreSQL", "Firebase", "Three.js"], t["mint"]),
        ("03 // AI, NLP & DATA", ["scikit-learn", "Hugging Face", "spaCy", "Pandas", "Pytest", "KNIME"], t["accent"]),
        ("04 // EMBEDDED & INFRA", ["ESP32-S3", "FreeRTOS", "Raspberry Pi", "Docker", "AWS", "Linux", "Autodesk Fusion"], t["amber"]),
    ]
    parts = [f'<rect x="1" y="1" width="1198" height="218" rx="10" fill="{t["card"]}" stroke="{t["border"]}"/>']
    for r, (lbl, pills, c) in enumerate(rows):
        y = 18 + r * 50
        if r > 0:
            parts.append(f'<line x1="22" y1="{y-8}" x2="1178" y2="{y-8}" stroke="{t["border"]}"/>')
        parts.append(f'<text x="24" y="{y+20}" fill="{c}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{esc(lbl)}</text>')
        px = 240
        for p in pills:
            pw = len(p) * 8 + 24
            parts.append(
                f'<rect x="{px}" y="{y+2}" width="{pw}" height="26" rx="6" fill="{t["pill"]}" stroke="{t["border"]}"/>'
                f'<text x="{px + pw/2}" y="{y+19}" text-anchor="middle" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="11.5">{esc(p)}</text>'
            )
            px += pw + 10
    return svg_wrap(220, "".join(parts), t)


def render_footer(t):
    body = (
        f'<rect x="1" y="1" width="1198" height="58" rx="10" fill="{t["card"]}" stroke="{t["border"]}"/>'
        f'<circle cx="26" cy="30" r="4" fill="{t["mint"]}" class="p"/>'
        f'<text x="40" y="34" fill="{t["ink"]}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">STATUS: BUILDING DISTRIBUTED SOFTWARE &amp; INTELLIGENT EDGE SYSTEMS</text>'
        f'<text x="1174" y="34" text-anchor="end" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="11">github.com/{esc(USER)}</text>'
    )
    return svg_wrap(60, body, t)


def main():
    gh = fetch_gh(USER)
    for mode, t in THEMES.items():
        out = "assets/dark" if mode == "dark" else "assets"
        os.makedirs(out, exist_ok=True)
        files = {
            "header-v1.svg": render_header(t),
            "s01.svg": render_sec("01", "WHOAMI", "PROFILE.SPEC", t),
            "whoami.svg": render_whoami(t),
            "s02.svg": render_sec("02", "SYSTEM MAP", "ARCHITECTURE.TOPOLOGY", t),
            "ecosystem.svg": render_ecosystem(t),
            "s03.svg": render_sec("03", "SELECTED SYSTEMS", "PRODUCTION & RESEARCH", t),
            "projects.svg": render_projects(t),
            "s04.svg": render_sec("04", "TELEMETRY", "METRICS & ACTIVITY", t),
            "telemetry.svg": render_telemetry(t),
            "github-stats.svg": render_stats(gh, t),
            "s05.svg": render_sec("05", "THE ROUTE", "TIMELINE & ROLES", t),
            "timeline.svg": render_timeline(t),
            "experience.svg": render_experience(t),
            "s06.svg": render_sec("06", "STACK", "TOOLS & RUNTIME", t),
            "stack.svg": render_stack(t),
            "footer.svg": render_footer(t),
        }
        for fn, content in files.items():
            with open(os.path.join(out, fn), "w", encoding="utf-8") as f:
                f.write(content)


if __name__ == "__main__":
    main()