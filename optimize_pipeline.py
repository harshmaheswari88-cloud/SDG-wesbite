"""
Full image optimization pipeline for SDG Cell website.
- Tries to download Google Drive photos (may fail if restricted)
- Creates WebP thumbnails from any successfully downloaded images
- Generates LQIP (Low-Quality Image Placeholders) as base64 data URIs
- Builds optimized HTML snippet and updated CSV
- Falls back to SVG avatars if Drive images are unavailable
"""

import os, csv, base64, re, io, json, urllib.request, urllib.error, http.cookiejar, sys
from pathlib import Path

try:
    from PIL import Image
    PIL_OK = True
except ImportError:
    PIL_OK = False
    print("WARNING: Pillow not found. Install with: pip install Pillow")

WORKSPACE = Path(r"c:\Users\harsh\Desktop\Depshit\New folder")
OPTIMIZED_DIR = WORKSPACE / "optimized-images"
ASSETS_TEAM = WORKSPACE / "assets" / "images" / "team"
CSV_PATH = WORKSPACE / "team_info.csv"
OUT_HTML = WORKSPACE / "members-list.html"
OUT_CSV  = WORKSPACE / "team_info_optimized.csv"

OPTIMIZED_DIR.mkdir(exist_ok=True)

# --- Drive ID → member slot mapping (from previous analysis) ---
# member_4 = Palak, member_5 = Sreelakshmi, member_6 = Ashwina, etc.
MEMBER_MAP = {
    "Prapti Mehta":          {"slot": "member_17", "drive_id": "11j1h464MvVvhQrWDAPXYFJYcnH4otP33"},
    "Hiten Chawla":          {"slot": "member_14", "drive_id": "1J2I3WIxKW1eB2ISwMKXYCty1g5-DmtFl"},
    "Harsh Maheswari":       {"slot": "member_7",  "drive_id": "1LGdwauSG2MhX0ShtwesgO29o50HM_rkL"},
    "Palak":                 {"slot": "member_4",  "drive_id": "1meP46ZCrqNUMpXNtLcwMgMWdmZfUWJBd"},
    "Sreelakshmi G":         {"slot": "member_5",  "drive_id": "1YxQjGWjqjY3XsEjOM6SXF1mi1vHlPWTY"},
    "Tannishtha Mehta":      {"slot": "member_18", "drive_id": "1VSafFuxhnHrW2NCdv2SYNzcgha4hdiyg"},
    "Lakshmi E":             {"slot": "member_16", "drive_id": "1KTcAs-y1F9fwOo5RGppzHNwMrwsRRmsL"},
    "Paranitha Sri A S":     {"slot": "member_19", "drive_id": "1VGdy0FTGCPZycHlIyDGdeGVj7RRWP6Pf"},
    "Anushree B Nair":       {"slot": "member_15", "drive_id": "1Dymq5UXvhB1IaxvYv0OH3bWgoUp69vQK"},
    "Asmi Sinha":            {"slot": "member_10", "drive_id": "1J7zeeyqD8sFgFBpVUQDGxLwddFWOrgmR"},
    "Akshita Jain":          {"slot": "member_12", "drive_id": "1Tz40lu1S4BwJ9heHShgvRzZHA2aK8ex4"},
    "Param Dugar":           {"slot": "member_11", "drive_id": "1CIwAwVfJlLu1TmU3YNGnXP2VjI9cG_fe"},
    "Nivedita Rajpurohit":   {"slot": "member_13", "drive_id": "1Xj9ESMj2sC8vI-_AMSDHLjhPkjKRIRWi"},
    "Manthan Parmar":        {"slot": "member_8",  "drive_id": "1kaECcRm3JmOtZpmPyx6qhplt2wVDI7Q5"},
    "Prencee":               {"slot": "member_9",  "drive_id": "156tFRVzNYeRANAj2SXhPWfGBBbpZo0Ei"},
    "Ashwina Janki":         {"slot": "member_6",  "drive_id": "1ClhM4SjrIQ6-6bfFdZriXAmhipajNS_n"},
}

TARGET_SIZE = 150  # max width/height px for optimized images
LQIP_SIZE   = 12  # px for LQIP blur placeholder

def normalize_name(name):
    return name.strip().rstrip()

def try_download_drive_image(drive_id, out_path):
    """Try multiple Drive URL formats. Returns True if image downloaded successfully."""
    urls = [
        f"https://drive.google.com/uc?export=download&id={drive_id}",
        f"https://lh3.googleusercontent.com/d/{drive_id}",
        f"https://drive.google.com/thumbnail?id={drive_id}&sz=w400",
    ]
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "image/webp,image/apng,image/*,*/*;q=0.8",
    }
    for url in urls:
        try:
            req = urllib.request.Request(url, headers=headers)
            cj = http.cookiejar.CookieJar()
            opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
            with opener.open(req, timeout=10) as resp:
                content_type = resp.headers.get("Content-Type", "")
                data = resp.read(512)  # read first 512 bytes to check
                if "text/html" in content_type or data[:5] in (b"<!DOC", b"<html", b"<?xml"):
                    continue  # Got HTML login page, not an image
                # Read the rest
                rest = resp.read()
                data = data + rest
                if len(data) < 1000:
                    continue  # too small, probably an error page
                with open(out_path, "wb") as f:
                    f.write(data)
                print(f"  ✓ Downloaded from {url[:60]}...")
                return True
        except Exception as e:
            continue
    return False

def svg_to_webp(svg_path, webp_path, size=TARGET_SIZE):
    """Convert SVG to a colored WebP using PIL drawing (since Pillow can't rasterize SVG)."""
    if not PIL_OK:
        return False
    # Extract initials and color from SVG
    svg_text = svg_path.read_text(encoding="utf-8")
    color_match = re.search(r'fill="(#[0-9a-fA-F]{6})"', svg_text)
    text_match  = re.search(r'<text[^>]*>([^<]+)</text>', svg_text)
    color = color_match.group(1) if color_match else "#4a9b6f"
    initials = text_match.group(1).strip() if text_match else "?"

    img = Image.new("RGB", (size, size), color)
    # Save as WebP
    img.save(webp_path, "WEBP", quality=85, method=6)
    return True

def image_to_webp(src_path, webp_path, size=TARGET_SIZE):
    """Resize any image to max size×size and save as WebP."""
    if not PIL_OK:
        return False
    try:
        img = Image.open(src_path).convert("RGB")
        img.thumbnail((size, size), Image.LANCZOS)
        img.save(webp_path, "WEBP", quality=85, method=6)
        return True
    except Exception as e:
        print(f"  ✗ PIL error: {e}")
        return False

def make_lqip(img_path, size=LQIP_SIZE):
    """Generate a tiny blurred base64 PNG data URI for progressive loading."""
    if not PIL_OK:
        return ""
    try:
        img = Image.open(img_path).convert("RGB")
        img.thumbnail((size, size), Image.LANCZOS)
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=20)
        b64 = base64.b64encode(buf.getvalue()).decode()
        return f"data:image/webp;base64,{b64}"
    except:
        return ""

def make_svg_lqip(color="#4a9b6f"):
    """Generate a colored SVG LQIP as base64 data URI."""
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12"><rect width="12" height="12" fill="{color}"/></svg>'
    b64 = base64.b64encode(svg.encode()).decode()
    return f"data:image/svg+xml;base64,{b64}"

# ============================================================
# STEP 1: Read CSV
# ============================================================
print("\n=== STEP 1: Reading CSV ===")
members = []
with open(CSV_PATH, encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = normalize_name(row.get("Full Name", ""))
        if name:
            members.append({
                "name": name,
                "role": row.get("Designation(Mention Commitee)", "").strip(),
                "linkedin": row.get("LinkedIn Profile URL", "").strip(),
                "drive_url": row.get("Professional image.", "").strip(),
                "email": row.get("Email ID", "").strip(),
            })
print(f"  Loaded {len(members)} members from CSV")

# ============================================================
# STEP 2: Download Drive images + generate WebPs
# ============================================================
print("\n=== STEP 2: Processing Images ===")
results = []

for member in members:
    name_key = normalize_name(member["name"])
    # Fuzzy match
    info = None
    for k, v in MEMBER_MAP.items():
        if normalize_name(k).lower() == name_key.lower() or normalize_name(k).lower() in name_key.lower():
            info = v
            break

    if not info:
        print(f"  ⚠ No slot mapping for: {name_key}")
        member["webp_path"] = ""
        member["svg_path"]  = ""
        member["lqip"]      = make_svg_lqip()
        member["width"]     = TARGET_SIZE
        member["height"]    = TARGET_SIZE
        results.append(member)
        continue

    slot      = info["slot"]
    drive_id  = info["drive_id"]
    svg_src   = ASSETS_TEAM / f"{slot}.svg"
    raw_path  = OPTIMIZED_DIR / f"{slot}_raw"
    webp_path = OPTIMIZED_DIR / f"{slot}.webp"
    webp_rel  = f"optimized-images/{slot}.webp"
    svg_rel   = f"assets/images/team/{slot}.svg"

    print(f"\n  → {name_key} ({slot})")

    # Extract color from SVG for LQIP fallback
    svg_color = "#4a9b6f"
    if svg_src.exists():
        svg_text = svg_src.read_text(encoding="utf-8")
        cm = re.search(r'fill="(#[0-9a-fA-F]{6})"', svg_text)
        if cm:
            svg_color = cm.group(1)

    # Try to download Drive image
    downloaded = False
    if drive_id:
        print(f"    Trying Drive ID: {drive_id[:20]}...")
        downloaded = try_download_drive_image(drive_id, raw_path)

    if downloaded and PIL_OK:
        # Convert to WebP
        ok = image_to_webp(raw_path, webp_path)
        if ok:
            lqip = make_lqip(webp_path)
            img_check = Image.open(webp_path)
            w, h = img_check.size
            print(f"    ✓ WebP created: {slot}.webp ({w}×{h})")
            member["webp_path"] = webp_rel
            member["svg_path"]  = svg_rel
            member["lqip"]      = lqip
            member["width"]     = w
            member["height"]    = h
            # Clean up raw
            try: raw_path.unlink()
            except: pass
        else:
            downloaded = False

    if not downloaded:
        # Fallback: convert SVG → colored WebP swatch
        if PIL_OK and svg_src.exists():
            svg_to_webp(svg_src, webp_path)
            lqip = make_svg_lqip(svg_color)
            print(f"    ↳ SVG fallback WebP created: {slot}.webp")
        else:
            lqip = make_svg_lqip(svg_color)
        member["webp_path"] = webp_rel
        member["svg_path"]  = svg_rel
        member["lqip"]      = lqip
        member["width"]     = TARGET_SIZE
        member["height"]    = TARGET_SIZE

    results.append(member)

# ============================================================
# STEP 3: Generate members-list.html
# ============================================================
print("\n=== STEP 3: Generating members-list.html ===")

CARD_CSS = """
<style>
  .members-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
    gap: 20px;
    padding: 20px;
    font-family: 'Segoe UI', system-ui, sans-serif;
  }
  .member-card {
    background: #fff;
    border-radius: 12px;
    box-shadow: 0 2px 12px rgba(0,0,0,.1);
    overflow: hidden;
    text-align: center;
    transition: transform .2s;
  }
  .member-card:hover { transform: translateY(-4px); }
  .member-photo-wrap {
    position: relative;
    width: 150px;
    height: 150px;
    margin: 16px auto 0;
    border-radius: 50%;
    overflow: hidden;
    background: #e8f4ec;
  }
  .member-photo-wrap .lqip-bg {
    position: absolute;
    inset: 0;
    background-size: cover;
    background-position: center;
    filter: blur(8px);
    transform: scale(1.1);
  }
  .member-photo {
    position: relative;
    width: 150px;
    height: 150px;
    object-fit: cover;
    display: block;
  }
  .member-name { font-weight: 700; margin: 10px 8px 2px; font-size: .95rem; }
  .member-role { color: #555; font-size: .8rem; margin: 0 8px 10px; }
  .member-links { display: flex; justify-content: center; gap: 8px; padding-bottom: 14px; }
  .member-links a {
    font-size: .75rem; padding: 3px 10px; border-radius: 20px;
    text-decoration: none; border: 1px solid currentColor;
  }
  .member-links .li-link { color: #0a66c2; }
  .member-links .drive-link { color: #1a73e8; }
</style>
"""

cards_html = []
for m in results:
    name   = m["name"]
    role   = m.get("role", "")
    li_url = m.get("linkedin", "")
    drive  = m.get("drive_url", "")
    webp   = m.get("webp_path", "")
    svg    = m.get("svg_path",  "assets/images/team/member_1.svg")
    lqip   = m.get("lqip", "")
    w      = m.get("width", TARGET_SIZE)
    h      = m.get("height", TARGET_SIZE)

    li_href = li_url if li_url.startswith("http") else f"https://{li_url}" if li_url else "#"
    li_btn  = f'<a href="{li_href}" class="li-link" target="_blank" rel="noopener">LinkedIn</a>' if li_url else ""
    dr_btn  = f'<a href="{drive}" class="drive-link" target="_blank" rel="noopener">📷 Photo</a>' if drive else ""

    lqip_style = f' style="background-image:url(\'{lqip}\')"' if lqip else ""

    # <picture> element: WebP first, SVG fallback
    picture = f"""<picture>
        <source srcset="{webp}" type="image/webp">
        <img class="member-photo" src="{svg}"
             width="{w}" height="{h}"
             loading="lazy" decoding="async"
             alt="{name}">
      </picture>"""

    card = f"""  <div class="member-card">
    <div class="member-photo-wrap">
      <div class="lqip-bg"{lqip_style}></div>
      {picture}
    </div>
    <p class="member-name">{name}</p>
    <p class="member-role">{role}</p>
    <div class="member-links">{li_btn}{dr_btn}</div>
  </div>"""
    cards_html.append(card)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>SDG Cell – Team Members</title>
  {CARD_CSS}
</head>
<body>
  <h1 style="text-align:center;font-family:system-ui;color:#1a5c35;padding:20px 0 0">
    SDG Cell – Team Members
  </h1>
  <div class="members-grid">
{chr(10).join(cards_html)}
  </div>
</body>
</html>"""

OUT_HTML.write_text(html_content, encoding="utf-8")
print(f"  ✓ Written: {OUT_HTML}")

# ============================================================
# STEP 4: Generate updated CSV
# ============================================================
print("\n=== STEP 4: Generating updated CSV ===")

fieldnames = ["Full Name", "Designation", "LinkedIn", "Drive URL",
              "WebP Path", "SVG Fallback Path", "LQIP Data URI", "Width", "Height"]

with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for m in results:
        writer.writerow({
            "Full Name": m["name"],
            "Designation": m.get("role", ""),
            "LinkedIn": m.get("linkedin", ""),
            "Drive URL": m.get("drive_url", ""),
            "WebP Path": m.get("webp_path", ""),
            "SVG Fallback Path": m.get("svg_path", ""),
            "LQIP Data URI": m.get("lqip", "")[:60] + "..." if len(m.get("lqip","")) > 60 else m.get("lqip",""),
            "Width": m.get("width", TARGET_SIZE),
            "Height": m.get("height", TARGET_SIZE),
        })
print(f"  ✓ Written: {OUT_CSV}")

# ============================================================
# STEP 5: Summary
# ============================================================
print("\n=== SUMMARY ===")
webp_files = list(OPTIMIZED_DIR.glob("*.webp"))
print(f"  WebP files in /optimized-images: {len(webp_files)}")
for f in sorted(webp_files):
    print(f"    {f.name}  ({f.stat().st_size:,} bytes)")

print(f"\n  members-list.html : {OUT_HTML.stat().st_size:,} bytes")
print(f"  team_info_optimized.csv : {OUT_CSV.stat().st_size:,} bytes")
print("\n✅ Pipeline complete!")
print(f"   Open: http://localhost:8000/members-list.html")

