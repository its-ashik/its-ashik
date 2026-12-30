import os, html

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")
os.makedirs(OUT_DIR, exist_ok=True)

PROJECTS = [
    {
        "slug": "project-1",
        "tag": "LIVE · CLOUDFLARE",
        "title": "Sunnah Circle",
        "desc1": "Multi-Vendor Islamic & Sunnah Tech Marketplace",
        "desc2": "Cloudflare Workers · Pages · D1 · 3 Live Portals",
        "accent": "#10B981",
        "accent_light": "#059669",
        "icon": "layers",
    },
    {
        "slug": "project-2",
        "tag": "PWA · FULL-STACK",
        "title": "First Takbir 40 Days",
        "desc1": "40-Day Takbir-e-Ula & Muhasaba Tracker App",
        "desc2": "Python REST API · SQLite · Scholar Admin Panel",
        "accent": "#38BDF8",
        "accent_light": "#0284C7",
        "icon": "compass",
    },
    {
        "slug": "project-3",
        "tag": "TYPESCRIPT · UI",
        "title": "EcoBite",
        "desc1": "Smart Surplus Food Marketplace & Dynamic Pricing",
        "desc2": "React · TypeScript · Vite · Tailwind CSS v4",
        "accent": "#34D399",
        "accent_light": "#047857",
        "icon": "leaf",
    },
    {
        "slug": "project-4",
        "tag": "E-COMMERCE · FIREBASE",
        "title": "New Kochi Drugs Centre",
        "desc1": "Online Pharmacy Platform (DGDA / DIMS Model)",
        "desc2": "JavaScript · Firebase Cloud Firestore · Responsive",
        "accent": "#F59E0B",
        "accent_light": "#D97706",
        "icon": "shield",
    },
    {
        "slug": "project-5",
        "tag": "PYTHON · AI",
        "title": "Taqwa Masala Automation",
        "desc1": "Modular Python AI Commerce & Webhook System",
        "desc2": "Python 3.12 · FastAPI · ARQ Workers · Redis",
        "accent": "#818CF8",
        "accent_light": "#4F46E5",
        "icon": "cpu",
    },
    {
        "slug": "project-6",
        "tag": "WEB · BRAND UI",
        "title": "Love For Cafe",
        "desc1": "Artisan Coffee & Fresh Pastries Brand Website",
        "desc2": "HTML5 · Modern CSS · Responsive Storefront",
        "accent": "#F472B6",
        "accent_light": "#DB2777",
        "icon": "spark",
    },
]

def icon_svg(kind, color):
    if kind == "layers":
        return f'''<polygon points="36,24 48,30 36,36 24,30" fill="{color}" fill-opacity="0.9"/>
                   <polyline points="24,36 36,42 48,36" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
                   <polyline points="24,42 36,48 48,42" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" opacity="0.65"/>'''
    if kind == "compass":
        return f'''<circle cx="36" cy="36" r="11" stroke="{color}" stroke-width="2.2"/>
                   <polygon points="36,29 39,36 36,43 33,36" fill="{color}"/>'''
    if kind == "leaf":
        return f'''<path d="M27 44 C27 32, 34 26, 45 26 C45 37, 39 44, 27 44 Z" fill="{color}" fill-opacity="0.22" stroke="{color}" stroke-width="2.2" stroke-linejoin="round"/>
                   <path d="M27 44 L38 33" stroke="{color}" stroke-width="2" stroke-linecap="round"/>'''
    if kind == "shield":
        return f'''<path d="M36 24 L46 28 V35 C46 41.5 41.5 46 36 48 C30.5 46 26 41.5 26 35 V28 Z" fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-width="2.2" stroke-linejoin="round"/>
                   <path d="M36 31 V41 M31 36 H41" stroke="{color}" stroke-width="2.2" stroke-linecap="round"/>'''
    if kind == "cpu":
        return f'''<rect x="29" y="29" width="14" height="14" rx="3" fill="{color}" fill-opacity="0.2" stroke="{color}" stroke-width="2.2"/>
                   <path d="M33 24 V29 M39 24 V29 M33 43 V48 M39 43 V48 M24 33 H29 M24 39 H29 M43 33 H48 M43 39 H48" stroke="{color}" stroke-width="2" stroke-linecap="round"/>'''
    return f'''<path d="M36 24 L38.8 32.2 L47 35 L38.8 37.8 L36 46 L33.2 37.8 L25 35 L33.2 32.2 Z" fill="{color}" fill-opacity="0.25" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>'''

def render_card(p, dark=True):
    bg = "#0F172A" if dark else "#FFFFFF"
    bg2 = "#1E293B" if dark else "#F8FAFC"
    border = "#334155" if dark else "#CBD5E1"
    title_col = "#F8FAFC" if dark else "#0F172A"
    desc1_col = "#CBD5E1" if dark else "#334155"
    desc2_col = "#94A3B8" if dark else "#64748B"
    icon_bg = "#1E293B" if dark else "#F1F5F9"
    accent = p["accent"] if dark else p["accent_light"]
    tag_bg = "#1E293B" if dark else "#F1F5F9"
    arrow_bg = "#1E293B" if dark else "#EFF6FF"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 128" width="460" height="128" fill="none">
  <defs>
    <linearGradient id="cg_{p['slug']}" x1="0" y1="0" x2="460" y2="128" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    </style>
  </defs>
  <rect x="1" y="1" width="458" height="126" rx="14" fill="url(#cg_{p['slug']})" stroke="{border}" stroke-width="1.4"/>
  <rect x="1" y="1" width="5" height="126" rx="2.5" fill="{accent}"/>

  <!-- 3D Icon Box -->
  <rect x="18" y="18" width="36" height="36" rx="10" fill="{icon_bg}" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.2"/>
  {icon_svg(p['icon'], accent)}

  <!-- Title & Tag -->
  <text x="66" y="34" class="sans" font-size="16" font-weight="700" fill="{title_col}">{html.escape(p['title'])}</text>
  <rect x="66" y="42" width="{len(p['tag']) * 6.8 + 16:.0f}" height="18" rx="5" fill="{tag_bg}" stroke="{accent}" stroke-opacity="0.35"/>
  <text x="74" y="54" class="mono" font-size="9.5" font-weight="600" fill="{accent}">{html.escape(p['tag'])}</text>

  <!-- Arrow Button -->
  <rect x="410" y="18" width="32" height="32" rx="8" fill="{arrow_bg}" stroke="{accent}" stroke-opacity="0.4"/>
  <path d="M421 34 H431 M427 30 L431 34 L427 38" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Descriptions -->
  <text x="20" y="84" class="sans" font-size="12.5" font-weight="500" fill="{desc1_col}">{html.escape(p['desc1'])}</text>
  <text x="20" y="106" class="mono" font-size="11" fill="{desc2_col}">{html.escape(p['desc2'])}</text>
</svg>
'''

for p in PROJECTS:
    for mode, is_dark in [("dark", True), ("light", False)]:
        path = os.path.join(OUT_DIR, f"{p['slug']}-{mode}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(render_card(p, dark=is_dark))
        print("Wrote", path)
