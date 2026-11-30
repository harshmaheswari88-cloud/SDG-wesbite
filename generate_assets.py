# Python script to generate SVG graphics for Christ University SDG Cell website
import os

os.makedirs("assets/images/sdg_icons", exist_ok=True)
os.makedirs("assets/images/gallery", exist_ok=True)
os.makedirs("assets/images/team", exist_ok=True)
os.makedirs("SDG_Cell_Website_Assets/01_Banners", exist_ok=True)
os.makedirs("SDG_Cell_Website_Assets/02_SDG_Icons", exist_ok=True)
os.makedirs("SDG_Cell_Website_Assets/04_Team_Photos", exist_ok=True)
os.makedirs("SDG_Cell_Website_Assets/05_Photo_Gallery", exist_ok=True)

# 1. 17 SDGs metadata
sdgs = [
    {"num": 1, "title": "NO POVERTY", "color": "#E5243B", "icon": "poverty"},
    {"num": 2, "title": "ZERO HUNGER", "color": "#DDA63A", "icon": "hunger"},
    {"num": 3, "title": "GOOD HEALTH & WELL-BEING", "color": "#4C9F38", "icon": "health"},
    {"num": 4, "title": "QUALITY EDUCATION", "color": "#C5192D", "icon": "education"},
    {"num": 5, "title": "GENDER EQUALITY", "color": "#FF3A21", "icon": "gender"},
    {"num": 6, "title": "CLEAN WATER & SANITATION", "color": "#26BDE2", "icon": "water"},
    {"num": 7, "title": "AFFORDABLE & CLEAN ENERGY", "color": "#FCC30B", "icon": "energy", "text_dark": True},
    {"num": 8, "title": "DECENT WORK & ECONOMIC GROWTH", "color": "#A21942", "icon": "work"},
    {"num": 9, "title": "INDUSTRY, INNOVATION & INFRASTRUCTURE", "color": "#FD6925", "icon": "industry"},
    {"num": 10, "title": "REDUCED INEQUALITIES", "color": "#DD1367", "icon": "inequality"},
    {"num": 11, "title": "SUSTAINABLE CITIES & COMMUNITIES", "color": "#FD9D24", "icon": "cities"},
    {"num": 12, "title": "RESPONSIBLE CONSUMPTION & PRODUCTION", "color": "#BF8B2E", "icon": "consumption"},
    {"num": 13, "title": "CLIMATE ACTION", "color": "#3F7E44", "icon": "climate"},
    {"num": 14, "title": "LIFE BELOW WATER", "color": "#0A97D9", "icon": "water_life"},
    {"num": 15, "title": "LIFE ON LAND", "color": "#56C02B", "icon": "land_life"},
    {"num": 16, "title": "PEACE, JUSTICE & STRONG INSTITUTIONS", "color": "#00689D", "icon": "peace"},
    {"num": 17, "title": "PARTNERSHIPS FOR THE GOALS", "color": "#19486A", "icon": "partnerships"}
]

# SVG Icon templates for each SDG
def get_icon_svg(icon_type, color_is_dark):
    fill = "#1a1a1a" if color_is_dark else "#ffffff"
    
    if icon_type == "poverty":
        # Family silhouette
        return f'''
        <g fill="{fill}">
            <circle cx="95" cy="155" r="14"/>
            <path d="M80 185 c0 -15 30 -15 30 0 v35 h-30 z"/>
            <circle cx="130" cy="145" r="16"/>
            <path d="M112 180 c0 -20 36 -20 36 0 v40 h-36 z"/>
            <circle cx="165" cy="150" r="15"/>
            <path d="M150 182 c0 -18 30 -18 30 0 v38 h-30 z"/>
            <circle cx="200" cy="160" r="12"/>
            <path d="M188 188 c0 -12 24 -12 24 0 v32 h-24 z"/>
        </g>'''
    elif icon_type == "hunger":
        # Bowl of food with steam
        return f'''
        <g fill="{fill}">
            <path d="M70 160 c10 65 150 65 160 0 z"/>
            <ellipse cx="150" cy="160" rx="80" ry="12"/>
            <path d="M115 138 c-6 -12 6 -20 0 -32" stroke="{fill}" stroke-width="4" fill="none" stroke-linecap="round"/>
            <path d="M150 135 c-6 -15 6 -24 0 -38" stroke="{fill}" stroke-width="4" fill="none" stroke-linecap="round"/>
            <path d="M185 138 c-6 -12 6 -20 0 -32" stroke="{fill}" stroke-width="4" fill="none" stroke-linecap="round"/>
        </g>'''
    elif icon_type == "health":
        # Heart with heartbeat pulse line
        return f'''
        <g fill="{fill}">
            <path d="M150 215 l-10 -10 c-45 -42 -75 -69 -75 -103 c0 -28 22 -50 50 -50 c16 0 31 8 35 20 c4 -12 19 -20 35 -20 c28 0 50 22 50 50 c0 34 -30 61 -75 103 z" fill-opacity="0.25"/>
            <path d="M75 145 l35 0 l12 -28 l18 55 l16 -40 l10 13 l49 0" stroke="{fill}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        </g>'''
    elif icon_type == "education":
        # Graduation cap and open book
        return f'''
        <g fill="{fill}">
            <polygon points="150,90 230,125 150,160 70,125"/>
            <path d="M100 142 v30 c0 15 50 28 50 28 s50 -13 50 -28 v-30"/>
            <path d="M225 130 v50 c-5 5 -15 5 -15 0 v-45" fill="none" stroke="{fill}" stroke-width="3"/>
            <circle cx="218" cy="182" r="5"/>
        </g>'''
    elif icon_type == "gender":
        # Gender symbols entwined
        return f'''
        <g stroke="{fill}" stroke-width="6" fill="none" stroke-linecap="round">
            <circle cx="125" cy="160" r="32"/>
            <path d="M125 192 v28"/>
            <path d="M110 206 h30"/>
            <circle cx="170" cy="130" r="30"/>
            <path d="M192 108 l25 -25"/>
            <path d="M195 83 h22 v22"/>
        </g>'''
    elif icon_type == "water":
        # Water drop with drinking glass
        return f'''
        <g fill="{fill}">
            <path d="M150 90 C120 140 100 165 100 190 C100 218 122 240 150 240 C178 240 200 218 200 190 C200 165 180 140 150 90 Z"/>
            <path d="M85 140 h130 l-15 85 h-100 z" fill="none" stroke="{fill}" stroke-width="5" stroke-opacity="0.3"/>
        </g>'''
    elif icon_type == "energy":
        # Sun with power rays
        return f'''
        <g fill="{fill}">
            <circle cx="150" cy="160" r="35"/>
            <path d="M150 90 v22 M150 208 v22 M80 160 h22 M198 160 h22 M100 110 l16 16 M184 194 l16 16 M100 210 l16 -16 M184 126 l16 -16" stroke="{fill}" stroke-width="6" stroke-linecap="round"/>
        </g>'''
    elif icon_type == "work":
        # Economic growth arrow on bar chart
        return f'''
        <g fill="{fill}">
            <rect x="75" y="185" width="22" height="40" rx="3"/>
            <rect x="108" y="160" width="22" height="65" rx="3"/>
            <rect x="141" y="135" width="22" height="90" rx="3"/>
            <rect x="174" y="105" width="22" height="120" rx="3"/>
            <rect x="207" y="80" width="22" height="145" rx="3"/>
            <path d="M75 160 l45 -35 l35 25 l65 -60" fill="none" stroke="{fill}" stroke-width="5" stroke-linecap="round"/>
            <polygon points="220,90 230,85 220,105"/>
        </g>'''
    elif icon_type == "industry":
        # Gears and innovation cube
        return f'''
        <g fill="{fill}" stroke="{fill}">
            <circle cx="120" cy="140" r="22" fill="none" stroke-width="10"/>
            <circle cx="120" cy="140" r="9"/>
            <circle cx="178" cy="175" r="18" fill="none" stroke-width="8"/>
            <circle cx="178" cy="175" r="7"/>
            <path d="M120 108 v8 M120 164 v8 M88 140 h8 M144 140 h8" stroke-width="8" stroke-linecap="round"/>
            <path d="M178 150 v5 M178 195 v5 M153 175 h5 M198 175 h5" stroke-width="6" stroke-linecap="round"/>
        </g>'''
    elif icon_type == "inequality":
        # Equal sign inside stylized circle
        return f'''
        <g fill="{fill}">
            <circle cx="150" cy="155" r="65" fill="none" stroke="{fill}" stroke-width="8"/>
            <rect x="105" y="135" width="90" height="14" rx="4"/>
            <rect x="105" y="165" width="90" height="14" rx="4"/>
        </g>'''
    elif icon_type == "cities":
        # Buildings and green roof
        return f'''
        <g fill="{fill}">
            <rect x="75" y="130" width="35" height="90" rx="2"/>
            <rect x="115" y="100" width="45" height="120" rx="2"/>
            <rect x="165" y="145" width="30" height="75" rx="2"/>
            <rect x="200" y="120" width="28" height="100" rx="2"/>
            <circle cx="138" cy="120" r="4" fill="{'#FCC30B' if color_is_dark else '#ffffff'}" fill-opacity="0.8"/>
            <circle cx="138" cy="140" r="4" fill="{'#FCC30B' if color_is_dark else '#ffffff'}" fill-opacity="0.8"/>
            <circle cx="138" cy="160" r="4" fill="{'#FCC30B' if color_is_dark else '#ffffff'}" fill-opacity="0.8"/>
        </g>'''
    elif icon_type == "consumption":
        # Infinity recycling loop
        return f'''
        <g stroke="{fill}" stroke-width="8" fill="none" stroke-linecap="round">
            <path d="M115 155 C90 120 60 155 85 180 C110 205 150 155 185 130 C210 110 240 145 215 170 C190 195 150 155 115 155 Z"/>
        </g>'''
    elif icon_type == "climate":
        # Globe with protective eye/leaves
        return f'''
        <g fill="{fill}">
            <circle cx="150" cy="155" r="50" fill="none" stroke="{fill}" stroke-width="6"/>
            <path d="M102 155 h96 M150 105 v100" stroke="{fill}" stroke-width="4"/>
            <ellipse cx="150" cy="155" rx="25" ry="50" fill="none" stroke="{fill}" stroke-width="4"/>
            <path d="M80 120 C110 90 190 90 220 120" stroke="{fill}" stroke-width="6" fill="none" stroke-linecap="round"/>
        </g>'''
    elif icon_type == "water_life":
        # Marine life and waves
        return f'''
        <g fill="{fill}">
            <path d="M120 140 c25 -25 70 -10 80 15 c-10 25 -55 40 -80 15 c-15 10 -25 5 -30 -5 c10 -5 15 -15 30 -25 z"/>
            <circle cx="180" cy="145" r="3" fill="#0A97D9"/>
            <path d="M70 190 q20 -15 40 0 t40 0 t40 0 t40 0" fill="none" stroke="{fill}" stroke-width="5" stroke-linecap="round"/>
            <path d="M70 210 q20 -15 40 0 t40 0 t40 0 t40 0" fill="none" stroke="{fill}" stroke-width="5" stroke-linecap="round"/>
        </g>'''
    elif icon_type == "land_life":
        # Tree with foliage
        return f'''
        <g fill="{fill}">
            <path d="M142 170 v50 h16 v-50 z"/>
            <circle cx="150" cy="130" r="42"/>
            <circle cx="120" cy="145" r="28"/>
            <circle cx="180" cy="145" r="28"/>
            <path d="M135 220 c-20 0 -30 10 -40 10 M165 220 c20 0 30 10 40 10" stroke="{fill}" stroke-width="4" stroke-linecap="round"/>
        </g>'''
    elif icon_type == "peace":
        # Scales of justice & dove peace olive
        return f'''
        <g stroke="{fill}" stroke-width="5" fill="none" stroke-linecap="round">
            <path d="M150 90 v120"/>
            <path d="M120 210 h60"/>
            <path d="M100 115 h100"/>
            <path d="M100 115 l-20 40 h40 z"/>
            <path d="M200 115 l-20 40 h40 z"/>
            <circle cx="150" cy="90" r="7" fill="{fill}"/>
        </g>'''
    elif icon_type == "partnerships":
        # Connected circle rings
        return f'''
        <g stroke="{fill}" stroke-width="6" fill="none">
            <circle cx="125" cy="135" r="28"/>
            <circle cx="175" cy="135" r="28"/>
            <circle cx="150" cy="175" r="28"/>
        </g>'''
    return ""

for s in sdgs:
    num = s["num"]
    title = s["title"]
    color = s["color"]
    is_dark = s.get("text_dark", False)
    text_color = "#1a1a1a" if is_dark else "#ffffff"
    icon_svg = get_icon_svg(s["icon"], is_dark)
    
    # Generate SVG
    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">
  <rect width="300" height="300" fill="{color}" rx="8"/>
  <text x="24" y="52" font-family="'Open Sans', 'Helvetica Neue', Arial, sans-serif" font-weight="900" font-size="38" fill="{text_color}">{num}</text>
  <text x="24" y="80" font-family="'Open Sans', 'Helvetica Neue', Arial, sans-serif" font-weight="800" font-size="15" fill="{text_color}" letter-spacing="0.5">
'''
    # Split title into lines
    words = title.split(" ")
    lines = []
    curr = ""
    for w in words:
        if len(curr + " " + w) <= 18:
            curr = (curr + " " + w).strip()
        else:
            lines.append(curr)
            curr = w
    if curr:
        lines.append(curr)
        
    y_offset = 78
    for line in lines:
        escaped_line = line.replace("&", "&amp;")
        svg_content += f'    <tspan x="24" y="{y_offset}">{escaped_line}</tspan>\n'
        y_offset += 16
        
    svg_content += f'''  </text>
  {icon_svg}
</svg>'''

    # Save in both places
    with open(f"assets/images/sdg_icons/sdg_{num}.svg", "w", encoding="utf-8") as f:
        f.write(svg_content)
    with open(f"SDG_Cell_Website_Assets/02_SDG_Icons/E_WEB_{num:02d}.svg", "w", encoding="utf-8") as f:
        f.write(svg_content)

print("Generated 17 SDG SVG icons successfully!")

