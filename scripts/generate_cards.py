import os, html

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")
os.makedirs(OUT_DIR, exist_ok=True)

BUTTONS = [
    {"slug": "btn-github", "label": "GitHub", "sub": "@its-ashik", "accent_d": "#38BDF8", "accent_l": "#0284C7", "icon": "github", "width": 168},
    {"slug": "btn-linkedin", "label": "LinkedIn", "sub": "md-ashik-ai", "accent_d": "#60A5FA", "accent_l": "#0A66C2", "icon": "linkedin", "width": 176},
    {"slug": "btn-facebook", "label": "Facebook", "sub": "mdashik4129", "accent_d": "#818CF8", "accent_l": "#1877F2", "icon": "facebook", "width": 174},
    {"slug": "btn-live", "label": "Live Demo", "sub": "Sunnah Circle", "accent_d": "#34D399", "accent_l": "#059669", "icon": "globe", "width": 184},
    {"slug": "btn-email", "label": "Email", "sub": "Contact Me", "accent_d": "#FBBF24", "accent_l": "#D97706", "icon": "mail", "width": 164},
]

def btn_icon(kind, col):
    if kind == "github":
        return f'<path d="M22 14a8 8 0 0 0-2.53 15.59c.4.07.55-.17.55-.38v-1.35c-2.24.49-2.71-.95-2.71-.95-.36-.93-.89-1.18-.89-1.18-.73-.5.05-.49.05-.49.8.06 1.23.82 1.23.82.72 1.23 1.88.87 2.34.67.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8 8 0 0 0 22 14Z" fill="{col}"/>'
    if kind == "linkedin":
        return f'<rect x="14" y="14" width="16" height="16" rx="3.5" stroke="{col}" stroke-width="1.8"/><path d="M18.5 20.5v5M18.5 18v.2M22 25.5v-3a2 2 0 0 1 4 0v3" stroke="{col}" stroke-width="1.8" stroke-linecap="round"/>'
    if kind == "facebook":
        return f'<circle cx="22" cy="22" r="8" stroke="{col}" stroke-width="1.8"/><path d="M23.5 17.5h-1.3a1.7 1.7 0 0 0-1.7 1.7V26M19 22h4" stroke="{col}" stroke-width="1.8" stroke-linecap="round"/>'
    if kind == "globe":
        return f'<circle cx="22" cy="22" r="8" stroke="{col}" stroke-width="1.8"/><ellipse cx="22" cy="22" rx="3.6" ry="8" stroke="{col}" stroke-width="1.5"/><line x1="14" y1="22" x2="30" y2="22" stroke="{col}" stroke-width="1.5"/>'
    return f'<rect x="14" y="16" width="16" height="12" rx="2.5" stroke="{col}" stroke-width="1.8"/><path d="M15 17.5l7 5 7-5" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'

def render_btn(b, dark=True):
    w = b["width"]
    bg = "#0B1120" if dark else "#FFFFFF"
    border = "#1E293B" if dark else "#CBD5E1"
    label_c = "#94A3B8" if dark else "#64748B"
    sub_c = "#F8FAFC" if dark else "#0F172A"
    accent = b["accent_d"] if dark else b["accent_l"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 44" width="{w}" height="44" fill="none">
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
  </style>
  <rect x="1" y="1" width="{w-2}" height="42" rx="11" fill="{bg}" stroke="{border}" stroke-width="1.3"/>
  {btn_icon(b["icon"], accent)}
  <text x="39" y="18" class="mono" font-size="9.5" font-weight="600" fill="{label_c}">{html.escape(b["label"].upper())}</text>
  <text x="39" y="32" class="sans" font-size="12.5" font-weight="700" fill="{sub_c}">{html.escape(b["sub"])}</text>
</svg>
'''

PROJECTS = [
    {
        "num": "01",
        "slug": "project-1",
        "tag": "LIVE · CLOUDFLARE EDGE",
        "title": "Sunnah Circle",
        "desc1": "Multi-vendor Islamic & Sunnah tech marketplace",
        "desc2": "with Customer, Vendor & Super Admin edge portals.",
        "stack": "Cloudflare Workers · Pages · D1",
        "accent_d": "#10B981",
        "accent_l": "#059669",
        "wire": "portals",
    },
    {
        "num": "02",
        "slug": "project-2",
        "tag": "FULL-STACK · PWA",
        "title": "First Takbir 40 Days",
        "desc1": "Bilingual 40-day Takbir-e-Ula & Muhasaba tracker",
        "desc2": "featuring scholar admin panel, audio & quizzes.",
        "stack": "Python REST API · SQLite · PWA",
        "accent_d": "#38BDF8",
        "accent_l": "#0284C7",
        "wire": "tracker",
    },
    {
        "num": "03",
        "slug": "project-3",
        "tag": "REACT · TYPESCRIPT",
        "title": "EcoBite",
        "desc1": "Smart surplus food marketplace & dynamic pricing",
        "desc2": "platform engineered with a 54-item tested catalog.",
        "stack": "React · TypeScript · Tailwind v4",
        "accent_d": "#34D399",
        "accent_l": "#047857",
        "wire": "grid",
    },
    {
        "num": "04",
        "slug": "project-4",
        "tag": "E-COMMERCE · FIREBASE",
        "title": "New Kochi Drugs Centre",
        "desc1": "Full-featured online pharmacy modeled after DGDA",
        "desc2": "& DIMS medical catalogs with real-time orders.",
        "stack": "JavaScript · Firebase Firestore",
        "accent_d": "#F59E0B",
        "accent_l": "#D97706",
        "wire": "catalog",
    },
    {
        "num": "05",
        "slug": "project-5",
        "tag": "PYTHON · AI AUTOMATION",
        "title": "Taqwa Masala Automation",
        "desc1": "Modular Python AI commerce & webhook backend",
        "desc2": "orchestrating async background workers at scale.",
        "stack": "Python 3.12 · FastAPI · ARQ · Redis",
        "accent_d": "#818CF8",
        "accent_l": "#4F46E5",
        "wire": "pipeline",
    },
    {
        "num": "06",
        "slug": "project-6",
        "tag": "BRAND UI · STOREFRONT",
        "title": "Love For Cafe",
        "desc1": "Artisan coffee & fresh pastries brand web storefront",
        "desc2": "built with clean layout hierarchy & responsive UI.",
        "stack": "HTML5 · Modern CSS · Responsive UI",
        "accent_d": "#F472B6",
        "accent_l": "#DB2777",
        "wire": "showcase",
    },
]

def mini_wireframe(kind, accent, dark):
    panel = "#070B14" if dark else "#F1F5F9"
    stroke = "#1E293B" if dark else "#CBD5E1"
    muted = "#334155" if dark else "#94A3B8"
    # Positioned at x=352..460, y=54..136
    base = f'<rect x="350" y="54" width="112" height="84" rx="10" fill="{panel}" stroke="{stroke}"/>'
    if kind == "portals":
        return base + f'''
        <polygon points="406,66 438,80 406,94 374,80" fill="{accent}" fill-opacity="0.85"/>
        <polygon points="406,82 438,96 406,110 374,96" fill="{accent}" fill-opacity="0.45"/>
        <polygon points="406,98 438,112 406,126 374,112" fill="{accent}" fill-opacity="0.22"/>'''
    if kind == "tracker":
        return base + f'''
        <rect x="362" y="68" width="88" height="8" rx="4" fill="{stroke}"/>
        <rect x="362" y="68" width="68" height="8" rx="4" fill="{accent}"/>
        <rect x="362" y="84" width="88" height="8" rx="4" fill="{stroke}"/>
        <rect x="362" y="84" width="52" height="8" rx="4" fill="{accent}" fill-opacity="0.75"/>
        <rect x="362" y="100" width="88" height="8" rx="4" fill="{stroke}"/>
        <rect x="362" y="100" width="78" height="8" rx="4" fill="{accent}" fill-opacity="0.5"/>
        <circle cx="370" cy="122" r="4" fill="{accent}"/><rect x="380" y="119" width="50" height="6" rx="3" fill="{muted}"/>'''
    if kind == "grid":
        return base + f'''
        <rect x="362" y="66" width="40" height="28" rx="5" fill="{accent}" fill-opacity="0.25" stroke="{accent}" stroke-opacity="0.5"/>
        <rect x="410" y="66" width="40" height="28" rx="5" fill="{stroke}"/>
        <rect x="362" y="100" width="40" height="26" rx="5" fill="{stroke}"/>
        <rect x="410" y="100" width="40" height="26" rx="5" fill="{accent}" fill-opacity="0.6"/>'''
    if kind == "catalog":
        return base + f'''
        <rect x="362" y="66" width="88" height="14" rx="4" fill="{stroke}"/>
        <circle cx="371" cy="73" r="3" fill="{accent}"/>
        <rect x="362" y="88" width="88" height="12" rx="3" fill="{accent}" fill-opacity="0.22"/>
        <rect x="362" y="106" width="66" height="10" rx="3" fill="{muted}"/>
        <rect x="362" y="120" width="48" height="8" rx="3" fill="{accent}" fill-opacity="0.6"/>'''
    if kind == "pipeline":
        return base + f'''
        <circle cx="372" cy="96" r="8" fill="{accent}" fill-opacity="0.25" stroke="{accent}" stroke-width="1.5"/>
        <circle cx="406" cy="78" r="8" fill="{accent}" fill-opacity="0.5" stroke="{accent}" stroke-width="1.5"/>
        <circle cx="406" cy="114" r="8" fill="{accent}" fill-opacity="0.5" stroke="{accent}" stroke-width="1.5"/>
        <circle cx="440" cy="96" r="8" fill="{accent}" stroke="{accent}" stroke-width="1.5"/>
        <path d="M380 93 L398 81 M380 99 L398 111 M414 81 L432 93 M414 111 L432 99" stroke="{accent}" stroke-width="1.4"/>'''
    return base + f'''
    <rect x="362" y="66" width="88" height="36" rx="6" fill="{accent}" fill-opacity="0.22" stroke="{accent}" stroke-opacity="0.55"/>
    <circle cx="406" cy="84" r="9" fill="{accent}" fill-opacity="0.7"/>
    <rect x="362" y="110" width="60" height="7" rx="3.5" fill="{muted}"/>
    <rect x="362" y="122" width="42" height="6" rx="3" fill="{accent}" fill-opacity="0.65"/>'''

def render_card(p, dark=True):
    bg1 = "#0B1120" if dark else "#FFFFFF"
    bg2 = "#111A2E" if dark else "#F8FAFC"
    border = "#1E293B" if dark else "#CBD5E1"
    title_col = "#F8FAFC" if dark else "#0F172A"
    desc_col = "#94A3B8" if dark else "#475569"
    stack_col = "#CBD5E1" if dark else "#334155"
    pill_bg = "#070B14" if dark else "#F1F5F9"
    accent = p["accent_d"] if dark else p["accent_l"]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 156" width="480" height="156" fill="none">
  <defs>
    <linearGradient id="cg_{p['slug']}" x1="0" y1="0" x2="480" y2="156" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    </style>
  </defs>
  <rect x="1" y="1" width="478" height="154" rx="15" fill="url(#cg_{p['slug']})" stroke="{border}" stroke-width="1.4"/>
  <rect x="20" y="1" width="90" height="3" rx="1.5" fill="{accent}"/>

  <!-- Header Row -->
  <text x="20" y="28" class="mono" font-size="11" font-weight="700" fill="{accent}">{p['num']}  /  {html.escape(p['tag'])}</text>
  <rect x="434" y="14" width="28" height="28" rx="8" fill="{pill_bg}" stroke="{accent}" stroke-opacity="0.4"/>
  <path d="M444 28 H452 M448.5 24.5 L452 28 L448.5 31.5" stroke="{accent}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Left Content -->
  <text x="20" y="64" class="sans" font-size="19" font-weight="800" fill="{title_col}">{html.escape(p['title'])}</text>
  <text x="20" y="88" class="sans" font-size="12.5" fill="{desc_col}">{html.escape(p['desc1'])}</text>
  <text x="20" y="105" class="sans" font-size="12.5" fill="{desc_col}">{html.escape(p['desc2'])}</text>

  <!-- Stack Pill -->
  <rect x="20" y="119" width="{len(p['stack']) * 6.4 + 20:.0f}" height="22" rx="6" fill="{pill_bg}" stroke="{border}"/>
  <text x="30" y="133.5" class="mono" font-size="10.5" font-weight="600" fill="{stack_col}">{html.escape(p['stack'])}</text>

  <!-- Mini 3D / UI Wireframe Preview -->
  {mini_wireframe(p['wire'], accent, dark)}
</svg>
'''

for b in BUTTONS:
    for mode, is_dark in [("dark", True), ("light", False)]:
        with open(os.path.join(OUT_DIR, f"{b['slug']}-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(render_btn(b, dark=is_dark))

for p in PROJECTS:
    for mode, is_dark in [("dark", True), ("light", False)]:
        with open(os.path.join(OUT_DIR, f"{p['slug']}-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(render_card(p, dark=is_dark))

print("Generated all bespoke buttons and 3D project cards.")
