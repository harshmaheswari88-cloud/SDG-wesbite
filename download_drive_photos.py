import csv
import os
import urllib.request
import ssl

ctx = ssl.create_default_context()
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

os.makedirs('assets/images/team', exist_ok=True)
os.makedirs('SDG_Cell_Website_Assets/04_Team_Photos', exist_ok=True)

with open('team_info.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    members = list(reader)

print(f"Checking Google Drive photos for {len(members)} team members...")
print("Note: If files are restricted to Christ University domain, make the Drive folder")
print("'Anyone with the link can view' so this script can download them anonymously.\n")

success_count = 0
for idx, row in enumerate(members, 4):  # member_1 to 3 are Patron & Faculty
    name = row['Full Name'].strip()
    drive_url = row['Professional image.'].strip()
    
    if not drive_url or 'id=' not in drive_url:
        print(f"[-] Member {idx} ({name}): No Drive ID found.")
        continue
        
    file_id = drive_url.split('id=')[-1].split('&')[0]
    
    # Try download endpoints
    endpoints = [
        f"https://drive.usercontent.google.com/download?id={file_id}&export=download",
        f"https://lh3.googleusercontent.com/d/{file_id}",
        f"https://drive.google.com/thumbnail?id={file_id}&sz=w800"
    ]
    
    downloaded = False
    for ep in endpoints:
        try:
            req = urllib.request.Request(ep, headers=headers)
            with urllib.request.urlopen(req, context=ctx, timeout=8) as resp:
                ct = resp.headers.get('Content-Type', '')
                data = resp.read()
                
                # Check if it's an actual image
                if 'image' in ct or data[:4] in [b'\xff\xd8\xff\xe0', b'\xff\xd8\xff\xe1', b'\x89PNG', b'RIFF']:
                    ext = '.png' if 'png' in ct or data.startswith(b'\x89PNG') else '.jpg'
                    target_path = f"assets/images/team/member_{idx}{ext}"
                    cms_path = f"SDG_Cell_Website_Assets/04_Team_Photos/member_{idx}{ext}"
                    
                    with open(target_path, 'wb') as out_f:
                        out_f.write(data)
                    with open(cms_path, 'wb') as out_f:
                        out_f.write(data)
                        
                    print(f"[+] Member {idx} ({name}): Successfully saved {target_path} ({len(data)} bytes, {ct})")
                    downloaded = True
                    success_count += 1
                    break
        except Exception:
            continue
            
    if not downloaded:
        print(f"[!] Member {idx} ({name}): Requires Christ University sign-in. Falling back to SVG avatar.")

print(f"\nDone! Downloaded {success_count}/{len(members)} photos.")

