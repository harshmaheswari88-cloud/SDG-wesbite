# Python script to generate Christ University branding, Hero banner, Thumbnail, Gallery, and Team assets
import os

# 1. Christ University Crest / Logo SVG
christ_logo_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 100" width="540" height="100">
  <!-- Crest Emblem -->
  <g transform="translate(10, 5)">
    <!-- Outer Shield with Gold Border -->
    <path d="M 45 5 C 68 5, 85 20, 85 45 C 85 75, 45 92, 45 92 C 45 92, 5 75, 5 45 C 5 20, 22 5, 45 5 Z" fill="#002147" stroke="#CFA846" stroke-width="3"/>
    
    <!-- Inner Radiant Rays -->
    <path d="M 45 12 L 45 35 M 32 18 L 41 33 M 58 18 L 49 33 M 22 28 L 39 36 M 68 28 L 51 36" stroke="#CFA846" stroke-width="2" stroke-linecap="round"/>
    
    <!-- Open Book / Bible (Symbol of Knowledge & Truth) -->
    <path d="M 22 45 Q 34 40 45 46 Q 56 40 68 45 L 68 62 Q 56 57 45 63 Q 34 57 22 62 Z" fill="#FFFFFF" stroke="#002147" stroke-width="1.5"/>
    <line x1="45" y1="46" x2="45" y2="63" stroke="#002147" stroke-width="1.5"/>
    <!-- Book lines -->
    <line x1="26" y1="48" x2="41" y2="48" stroke="#002147" stroke-width="1"/>
    <line x1="26" y1="52" x2="41" y2="52" stroke="#002147" stroke-width="1"/>
    <line x1="26" y1="56" x2="41" y2="56" stroke="#002147" stroke-width="1"/>
    <line x1="49" y1="48" x2="64" y2="48" stroke="#002147" stroke-width="1"/>
    <line x1="49" y1="52" x2="64" y2="52" stroke="#002147" stroke-width="1"/>
    <line x1="49" y1="56" x2="64" y2="56" stroke="#002147" stroke-width="1"/>
    
    <!-- Star / Cross -->
    <polygon points="45,18 47,24 53,24 48,28 50,34 45,30 40,34 42,28 37,24 43,24" fill="#CFA846"/>
    
    <!-- Banner Ribbon at bottom with "Excellence and Service" -->
    <path d="M 12 78 Q 45 70 78 78 L 74 86 Q 45 78 16 86 Z" fill="#CFA846"/>
    <text x="45" y="83" font-family="'Open Sans', sans-serif" font-size="5.5" font-weight="700" fill="#002147" text-anchor="middle" letter-spacing="0.5">EXCELLENCE AND SERVICE</text>
  </g>

  <!-- Typography: CHRIST (Deemed to be University) -->
  <text x="110" y="36" font-family="'Trajan Pro', 'Cinzel', 'Times New Roman', Georgia, serif" font-size="28" font-weight="800" fill="#002147" letter-spacing="2">CHRIST</text>
  <text x="112" y="54" font-family="'Open Sans', 'Segoe UI', Arial, sans-serif" font-size="12" font-weight="600" fill="#666666" letter-spacing="0.5">(DEEMED TO BE UNIVERSITY)</text>
  
  <!-- Divider -->
  <line x1="112" y1="63" x2="520" y2="63" stroke="#CFA846" stroke-width="2"/>
  
  <!-- Campus Subtitle -->
  <text x="112" y="80" font-family="'Open Sans', 'Segoe UI', Arial, sans-serif" font-size="13" font-weight="700" fill="#002147" letter-spacing="1">PUNE LAVASA CAMPUS</text>
  <text x="300" y="80" font-family="'Open Sans', 'Segoe UI', Arial, sans-serif" font-size="12" font-style="italic" font-weight="500" fill="#2E7D32">• The Hub of Analytics</text>
</svg>'''

with open("assets/images/christ_logo.svg", "w", encoding="utf-8") as f:
    f.write(christ_logo_svg)
with open("SDG_Cell_Website_Assets/01_Banners/christ_logo.svg", "w", encoding="utf-8") as f:
    f.write(christ_logo_svg)

# 2. Hero Banner (1920 x 450 px)
hero_banner_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 450" width="1920" height="450">
  <defs>
    <linearGradient id="skyGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#001833"/>
      <stop offset="40%" stop-color="#002147"/>
      <stop offset="80%" stop-color="#0f4532"/>
      <stop offset="100%" stop-color="#1b5e20"/>
    </linearGradient>
    <linearGradient id="goldGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#CFA846"/>
      <stop offset="50%" stop-color="#FCE082"/>
      <stop offset="100%" stop-color="#CFA846"/>
    </linearGradient>
    <linearGradient id="overlayGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#000000" stop-opacity="0.4"/>
      <stop offset="60%" stop-color="#000000" stop-opacity="0.1"/>
      <stop offset="100%" stop-color="#001833" stop-opacity="0.9"/>
    </linearGradient>
    <pattern id="gridPattern" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="rgba(255,255,255,0.04)" stroke-width="1"/>
    </pattern>
  </defs>

  <!-- Background Base -->
  <rect width="1920" height="450" fill="url(#skyGrad)"/>
  <rect width="1920" height="450" fill="url(#gridPattern)"/>

  <!-- Stylized Lavasa Mountain Silhouettes -->
  <path d="M 0 380 Q 280 220 600 320 T 1200 240 Q 1550 160 1920 330 L 1920 450 L 0 450 Z" fill="#082b20" opacity="0.6"/>
  <path d="M 0 410 Q 320 280 750 350 T 1450 310 Q 1700 250 1920 370 L 1920 450 L 0 450 Z" fill="#0f3d2a" opacity="0.75"/>
  <path d="M 0 430 C 400 390 800 440 1200 400 C 1600 360 1800 420 1920 420 L 1920 450 L 0 450 Z" fill="#1b5e20"/>

  <!-- Lake Water Ripple Reflection -->
  <path d="M 0 435 Q 480 425 960 435 T 1920 435 L 1920 450 L 0 450 Z" fill="#004d40" opacity="0.8"/>
  <line x1="200" y1="442" x2="450" y2="442" stroke="rgba(255,255,255,0.2)" stroke-width="2"/>
  <line x1="700" y1="444" x2="1100" y2="444" stroke="rgba(255,255,255,0.15)" stroke-width="1.5"/>
  <line x1="1350" y1="442" x2="1650" y2="442" stroke="rgba(255,255,255,0.2)" stroke-width="2"/>

  <!-- UN SDG 17 Color Wheel Circle Graphic (Right Side) -->
  <g transform="translate(1600, 225)">
    <!-- Outer glow ring -->
    <circle cx="0" cy="0" r="170" fill="none" stroke="rgba(207, 168, 70, 0.25)" stroke-width="4"/>
    <circle cx="0" cy="0" r="150" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>
    
    <!-- 17 Segments -->
    <!-- SDG 1 --> <path d="M 0 -140 A 140 140 0 0 1 50 -130 L 32 -85 A 90 90 0 0 0 0 -90 Z" fill="#E5243B"/>
    <!-- SDG 2 --> <path d="M 50 -130 A 140 140 0 0 1 95 -102 L 61 -66 A 90 90 0 0 0 32 -85 Z" fill="#DDA63A"/>
    <!-- SDG 3 --> <path d="M 95 -102 A 140 140 0 0 1 127 -60 L 82 -38 A 90 90 0 0 0 61 -66 Z" fill="#4C9F38"/>
    <!-- SDG 4 --> <path d="M 127 -60 A 140 140 0 0 1 140 -8 L 90 -5 A 90 90 0 0 0 82 -38 Z" fill="#C5192D"/>
    <!-- SDG 5 --> <path d="M 140 -8 A 140 140 0 0 1 133 45 L 85 29 A 90 90 0 0 0 90 -5 Z" fill="#FF3A21"/>
    <!-- SDG 6 --> <path d="M 133 45 A 140 140 0 0 1 107 90 L 69 58 A 90 90 0 0 0 85 29 Z" fill="#26BDE2"/>
    <!-- SDG 7 --> <path d="M 107 90 A 140 140 0 0 1 66 123 L 42 79 A 90 90 0 0 0 69 58 Z" fill="#FCC30B"/>
    <!-- SDG 8 --> <path d="M 66 123 A 140 140 0 0 1 16 139 L 10 89 A 90 90 0 0 0 42 79 Z" fill="#A21942"/>
    <!-- SDG 9 --> <path d="M 16 139 A 140 140 0 0 1 -36 135 L -23 87 A 90 90 0 0 0 10 89 Z" fill="#FD6925"/>
    <!-- SDG 10 --> <path d="M -36 135 A 140 140 0 0 1 -84 112 L -54 72 A 90 90 0 0 0 -23 87 Z" fill="#DD1367"/>
    <!-- SDG 11 --> <path d="M -84 112 A 140 140 0 0 1 -119 74 L -76 47 A 90 90 0 0 0 -54 72 Z" fill="#FD9D24"/>
    <!-- SDG 12 --> <path d="M -119 74 A 140 140 0 0 1 -138 23 L -89 15 A 90 90 0 0 0 -76 47 Z" fill="#BF8B2E"/>
    <!-- SDG 13 --> <path d="M -138 23 A 140 140 0 0 1 -137 -30 L -88 -19 A 90 90 0 0 0 -89 15 Z" fill="#3F7E44"/>
    <!-- SDG 14 --> <path d="M -137 -30 A 140 140 0 0 1 -115 -80 L -74 -51 A 90 90 0 0 0 -88 -19 Z" fill="#0A97D9"/>
    <!-- SDG 15 --> <path d="M -115 -80 A 140 140 0 0 1 -75 -118 L -48 -76 A 90 90 0 0 0 -74 -51 Z" fill="#56C02B"/>
    <!-- SDG 16 --> <path d="M -75 -118 A 140 140 0 0 1 -24 -138 L -15 -89 A 90 90 0 0 0 -48 -76 Z" fill="#00689D"/>
    <!-- SDG 17 --> <path d="M -24 -138 A 140 140 0 0 1 0 -140 L 0 -90 A 90 90 0 0 0 -15 -89 Z" fill="#19486A"/>

    <!-- Inner Core -->
    <circle cx="0" cy="0" r="70" fill="#002147" stroke="#CFA846" stroke-width="2"/>
    <text x="0" y="-8" font-family="'Open Sans', sans-serif" font-weight="800" font-size="16" fill="#CFA846" text-anchor="middle" letter-spacing="1">UNAI HUB 5</text>
    <text x="0" y="14" font-family="'Open Sans', sans-serif" font-weight="600" font-size="12" fill="#FFFFFF" text-anchor="middle">GLOBAL CHAIR</text>
    <text x="0" y="32" font-family="'Open Sans', sans-serif" font-weight="700" font-size="10" fill="#81c784" text-anchor="middle">2025–2027</text>
  </g>

  <!-- Left Content Overlay Area -->
  <rect width="1920" height="450" fill="url(#overlayGrad)"/>

  <g transform="translate(120, 80)">
    <!-- Pill Badge -->
    <rect x="0" y="0" width="460" height="34" rx="17" fill="rgba(207, 168, 70, 0.2)" stroke="#CFA846" stroke-width="1.5"/>
    <circle cx="18" cy="17" r="6" fill="#4CAF50"/>
    <text x="35" y="22" font-family="'Open Sans', sans-serif" font-size="12.5" font-weight="700" fill="#FCE082" letter-spacing="1">CHRIST (DEEMED TO BE UNIVERSITY) • PUNE LAVASA CAMPUS</text>

    <!-- Main Title -->
    <text x="0" y="90" font-family="'Trajan Pro', 'Cinzel', 'Times New Roman', Georgia, serif" font-weight="800" font-size="52" fill="#FFFFFF" letter-spacing="2">SUSTAINABLE DEVELOPMENT GOALS</text>
    <text x="0" y="150" font-family="'Trajan Pro', 'Cinzel', 'Times New Roman', Georgia, serif" font-weight="800" font-size="52" fill="url(#goldGrad)" letter-spacing="2">(SDG) CELL</text>

    <!-- Subtitle / Motto -->
    <text x="0" y="195" font-family="'Open Sans', sans-serif" font-size="19" font-weight="600" fill="#E0F2F1" letter-spacing="0.5">"Empowering Tomorrow: A beacon of equity, social responsibility, and environmental harmony."</text>
    
    <!-- Badges Row -->
    <g transform="translate(0, 230)">
      <!-- Badge 1: UNAI -->
      <rect x="0" y="0" width="220" height="46" rx="6" fill="rgba(0, 33, 71, 0.8)" stroke="#CFA846" stroke-width="1.2"/>
      <text x="15" y="20" font-family="'Open Sans', sans-serif" font-size="11" font-weight="800" fill="#CFA846">UN ACADEMIC IMPACT</text>
      <text x="15" y="36" font-family="'Open Sans', sans-serif" font-size="12" font-weight="600" fill="#FFFFFF">SDG Hub 5 Global Chair</text>

      <!-- Badge 2: Campus -->
      <rect x="235" y="0" width="230" height="46" rx="6" fill="rgba(46, 125, 50, 0.8)" stroke="#81C784" stroke-width="1.2"/>
      <text x="250" y="20" font-family="'Open Sans', sans-serif" font-size="11" font-weight="800" fill="#E8F5E9">PUNE LAVASA CAMPUS</text>
      <text x="250" y="36" font-family="'Open Sans', sans-serif" font-size="12" font-weight="600" fill="#FFFFFF">The Hub of Analytics &amp; Green Action</text>

      <!-- Badge 3: 17 Goals -->
      <rect x="480" y="0" width="190" height="46" rx="6" fill="rgba(255, 255, 255, 0.12)" stroke="rgba(255, 255, 255, 0.3)" stroke-width="1.2"/>
      <text x="495" y="20" font-family="'Open Sans', sans-serif" font-size="11" font-weight="800" fill="#FFEB3B">17 UN GOALS INTEGRATED</text>
      <text x="495" y="36" font-family="'Open Sans', sans-serif" font-size="12" font-weight="600" fill="#FFFFFF">Action • Research • Impact</text>
    </g>
  </g>
</svg>'''

with open("assets/images/hero_banner.svg", "w", encoding="utf-8") as f:
    f.write(hero_banner_svg)
with open("SDG_Cell_Website_Assets/01_Banners/hero_banner_desktop.svg", "w", encoding="utf-8") as f:
    f.write(hero_banner_svg)

# 3. Center Card Thumbnail (400 x 260 px)
center_card_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260" width="400" height="260">
  <defs>
    <linearGradient id="thumbGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#002147"/>
      <stop offset="60%" stop-color="#0f4532"/>
      <stop offset="100%" stop-color="#2e7d32"/>
    </linearGradient>
  </defs>
  <rect width="400" height="260" fill="url(#thumbGrad)"/>
  
  <!-- Decorative curves -->
  <path d="M 0 190 Q 150 140 280 180 T 400 160 L 400 260 L 0 260 Z" fill="#0b2c1f" opacity="0.6"/>
  <path d="M 0 210 Q 180 170 330 210 T 400 190 L 400 260 L 0 260 Z" fill="#1b5e20" opacity="0.8"/>
  
  <!-- UN SDG Wheel Mini -->
  <circle cx="330" cy="70" r="50" fill="none" stroke="#CFA846" stroke-width="4" stroke-dasharray="8 4"/>
  <circle cx="330" cy="70" r="38" fill="#002147"/>
  <text x="330" y="67" font-family="'Open Sans', sans-serif" font-size="11" font-weight="800" fill="#CFA846" text-anchor="middle">SDG</text>
  <text x="330" y="80" font-family="'Open Sans', sans-serif" font-size="9" font-weight="700" fill="#FFFFFF" text-anchor="middle">CELL</text>

  <!-- Content -->
  <rect x="24" y="24" width="160" height="24" rx="4" fill="rgba(207, 168, 70, 0.25)" stroke="#CFA846"/>
  <text x="32" y="40" font-family="'Open Sans', sans-serif" font-size="10" font-weight="800" fill="#FCE082" letter-spacing="0.5">PUNE LAVASA CAMPUS</text>

  <text x="24" y="85" font-family="'Open Sans', sans-serif" font-size="20" font-weight="800" fill="#FFFFFF">SUSTAINABLE</text>
  <text x="24" y="110" font-family="'Open Sans', sans-serif" font-size="20" font-weight="800" fill="#FFFFFF">DEVELOPMENT</text>
  <text x="24" y="135" font-family="'Open Sans', sans-serif" font-size="20" font-weight="800" fill="#CFA846">GOALS CELL</text>

  <line x1="24" y1="150" x2="240" y2="150" stroke="#CFA846" stroke-width="2"/>
  
  <text x="24" y="172" font-family="'Open Sans', sans-serif" font-size="11" font-weight="600" fill="#E0F2F1">UNAI SDG Hub 5 Chair</text>
  <text x="24" y="190" font-family="'Open Sans', sans-serif" font-size="10" fill="#B2DFDB">Empowering Ethical Leadership &amp; Green Action</text>

  <rect x="24" y="215" width="130" height="26" rx="4" fill="#CFA846"/>
  <text x="89" y="232" font-family="'Open Sans', sans-serif" font-size="10" font-weight="700" fill="#002147" text-anchor="middle">EXPLORE CELL →</text>
</svg>'''

with open("assets/images/center_card_thumbnail.svg", "w", encoding="utf-8") as f:
    f.write(center_card_svg)
with open("SDG_Cell_Website_Assets/01_Banners/center_card_thumbnail.svg", "w", encoding="utf-8") as f:
    f.write(center_card_svg)

# 4. UNAI Hub 5 Logo Badge SVG
unai_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 80" width="260" height="80">
  <rect width="260" height="80" rx="8" fill="#002147" stroke="#CFA846" stroke-width="2"/>
  <circle cx="40" cy="40" r="26" fill="#00689D"/>
  <circle cx="40" cy="40" r="22" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-dasharray="4 2"/>
  <text x="40" y="44" font-family="'Open Sans', sans-serif" font-weight="900" font-size="15" fill="#FFFFFF" text-anchor="middle">UNAI</text>
  
  <text x="76" y="28" font-family="'Open Sans', sans-serif" font-weight="800" font-size="11" fill="#CFA846" letter-spacing="0.5">SDG HUB 5 GLOBAL CHAIR</text>
  <text x="76" y="44" font-family="'Open Sans', sans-serif" font-weight="700" font-size="12" fill="#FFFFFF">GENDER EQUALITY</text>
  <text x="76" y="60" font-family="'Open Sans', sans-serif" font-weight="600" font-size="10" fill="#81C784">Cohort 2025 – 2027</text>
</svg>'''
with open("assets/images/unai_hub_5.svg", "w", encoding="utf-8") as f:
    f.write(unai_svg)

# 5. Gallery Photos (6 standardized events with university pipe naming)
events_gallery = [
    {
        "id": "event_1",
        "title": "Sustainability Week Inauguration - SDG Cell",
        "date": "12 February 2026",
        "campus": "Pune Lavasa Campus",
        "sdg_tag": "SDG 13: Climate Action",
        "bg_color": "#1b5e20",
        "icon_label": "🌿"
    },
    {
        "id": "event_2",
        "title": "Greenovation Bootcamp & Ideathon",
        "date": "09 September 2026",
        "campus": "Pune Lavasa Campus",
        "sdg_tag": "SDG 9: Innovation",
        "bg_color": "#004d40",
        "icon_label": "💡"
    },
    {
        "id": "event_3",
        "title": "UN World Youth Skills Day Workshop",
        "date": "15 July 2026",
        "campus": "Pune Lavasa Campus",
        "sdg_tag": "SDG 8: Decent Work",
        "bg_color": "#002147",
        "icon_label": "🎓"
    },
    {
        "id": "event_4",
        "title": "Mulshi Valley Afforestation & Cleanliness Drive",
        "date": "22 March 2026",
        "campus": "Pune Lavasa Campus",
        "sdg_tag": "SDG 15: Life on Land",
        "bg_color": "#2e7d32",
        "icon_label": "🌱"
    },
    {
        "id": "event_5",
        "title": "Navdhara Experiential Sustainability Fest",
        "date": "18 November 2025",
        "campus": "Pune Lavasa Campus",
        "sdg_tag": "SDG 12: Circular Economy",
        "bg_color": "#bf360c",
        "icon_label": "🔄"
    },
    {
        "id": "event_6",
        "title": "Investiture Ceremony of SDG Student Office Bearers",
        "date": "05 August 2025",
        "campus": "Pune Lavasa Campus",
        "sdg_tag": "SDG 17: Leadership",
        "bg_color": "#1a237e",
        "icon_label": "🎖️"
    }
]

import html

for ev in events_gallery:
    pipe_title = html.escape(f"{ev['title']} | {ev['date']} | {ev['campus']}")
    ev_title = html.escape(ev['title'])
    svg_img = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 533" width="800" height="533">
  <defs>
    <linearGradient id="grad_{ev['id']}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{ev['bg_color']}"/>
      <stop offset="100%" stop-color="#001428"/>
    </linearGradient>
  </defs>
  <rect width="800" height="533" fill="url(#grad_{ev['id']})"/>
  
  <!-- Decorative pattern -->
  <circle cx="700" cy="100" r="180" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="40"/>
  <circle cx="100" cy="450" r="140" fill="none" stroke="rgba(207,168,70,0.08)" stroke-width="30"/>
  
  <!-- Center graphical badge -->
  <g transform="translate(400, 210)">
    <circle cx="0" cy="0" r="65" fill="rgba(255,255,255,0.12)" stroke="#CFA846" stroke-width="3"/>
    <text x="0" y="16" font-size="48" text-anchor="middle">{ev['icon_label']}</text>
  </g>
  
  <!-- Campus Top Strip -->
  <rect x="0" y="0" width="800" height="50" fill="rgba(0, 33, 71, 0.85)"/>
  <text x="30" y="32" font-family="'Open Sans', sans-serif" font-size="14" font-weight="700" fill="#CFA846" letter-spacing="1">CHRIST (DEEMED TO BE UNIVERSITY) • PUNE LAVASA</text>
  <text x="770" y="32" font-family="'Open Sans', sans-serif" font-size="13" font-weight="600" fill="#81C784" text-anchor="end">{ev['sdg_tag']}</text>

  <!-- Lower Title Banner -->
  <rect x="0" y="380" width="800" height="153" fill="rgba(0, 15, 35, 0.92)"/>
  <line x1="0" y1="380" x2="800" y2="380" stroke="#CFA846" stroke-width="3"/>

  <text x="35" y="420" font-family="'Open Sans', sans-serif" font-size="22" font-weight="800" fill="#FFFFFF">{ev_title}</text>
  
  <!-- Official Pipe String Required by University CMS -->
  <rect x="35" y="440" width="730" height="34" rx="4" fill="rgba(255,255,255,0.08)"/>
  <text x="48" y="462" font-family="'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="600" fill="#FCE082">{pipe_title}</text>
  
  <text x="35" y="505" font-family="'Open Sans', sans-serif" font-size="12" fill="#B0BEC5">📍 Central Block Amphitheatre &amp; Valley Promenade • Verified Event Album</text>
  <text x="765" y="505" font-family="'Open Sans', sans-serif" font-size="13" font-weight="700" fill="#CFA846" text-anchor="end">VIEW 18 PHOTOS →</text>
</svg>'''
    with open(f"assets/images/gallery/{ev['id']}.svg", "w", encoding="utf-8") as f:
        f.write(svg_img)
    with open(f"SDG_Cell_Website_Assets/05_Photo_Gallery/{ev['id']}.svg", "w", encoding="utf-8") as f:
        f.write(svg_img)

# 6. Team Photos (Faculty & Student Coordinators)
team_members = [
    {"name": "Dr. Fr. Lijo Thomas", "role": "Director & Dean | Patron", "dept": "Administration", "avatar_color": "#002147", "initials": "LT"},
    {"name": "Dr. Preethi M.", "role": "Faculty Coordinator — SDG Cell", "dept": "School of Business & Management", "avatar_color": "#1b5e20", "initials": "PM"},
    {"name": "Prof. Deepak Kumar", "role": "Co-Coordinator — SDG Cell", "dept": "School of Sciences (Analytics)", "avatar_color": "#0d47a1", "initials": "DK"},
    {"name": "Aarav Sharma", "role": "Student President", "dept": "B.Sc Data Science (Final Year)", "avatar_color": "#b71c1c", "initials": "AS"},
    {"name": "Ananya Deshmukh", "role": "Student Vice-President", "dept": "BBA LLB (Honours)", "avatar_color": "#4a148c", "initials": "AD"},
    {"name": "Rohan Nair", "role": "Head — Research & Audits", "dept": "M.Sc Economics & Analytics", "avatar_color": "#004d40", "initials": "RN"},
    {"name": "Rhea Kulkarni", "role": "Head — Events & Outreach", "dept": "MBA (Sustainability & Analytics)", "avatar_color": "#e65100", "initials": "RK"},
    {"name": "Sanjana Rao", "role": "Head — Social Media & PR", "dept": "BA Media Studies", "avatar_color": "#311b92", "initials": "SR"}
]

for idx, tm in enumerate(team_members):
    tm_name = html.escape(tm['name'])
    tm_role = html.escape(tm['role'])
    tm_dept = html.escape(tm['dept'])
    tm_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">
  <rect width="300" height="300" fill="#f0f4f8" rx="8"/>
  <circle cx="150" cy="120" r="70" fill="{tm['avatar_color']}"/>
  <text x="150" y="138" font-family="'Open Sans', sans-serif" font-size="44" font-weight="800" fill="#FFFFFF" text-anchor="middle">{tm['initials']}</text>
  
  <rect x="0" y="215" width="300" height="85" fill="#FFFFFF"/>
  <line x1="0" y1="215" x2="300" y2="215" stroke="#CFA846" stroke-width="2"/>
  
  <text x="150" y="244" font-family="'Open Sans', sans-serif" font-size="16" font-weight="800" fill="#002147" text-anchor="middle">{tm_name}</text>
  <text x="150" y="264" font-family="'Open Sans', sans-serif" font-size="12" font-weight="600" fill="#2E7D32" text-anchor="middle">{tm_role}</text>
  <text x="150" y="282" font-family="'Open Sans', sans-serif" font-size="11" fill="#666666" text-anchor="middle">{tm_dept}</text>
</svg>'''
    with open(f"assets/images/team/member_{idx+1}.svg", "w", encoding="utf-8") as f:
        f.write(tm_svg)
    with open(f"SDG_Cell_Website_Assets/04_Team_Photos/member_{idx+1}.svg", "w", encoding="utf-8") as f:
        f.write(tm_svg)

print("Generated Logo, Hero Banner, Thumbnail, UNAI badge, Gallery, and Team assets successfully!")

