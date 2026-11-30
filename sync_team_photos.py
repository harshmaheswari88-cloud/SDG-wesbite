import os
import re
import shutil

from generate_team_assets import team_members

TEAM_DIR = os.path.join("assets", "images", "team")
os.makedirs(TEAM_DIR, exist_ok=True)

# Look for photos in current directory and TEAM_DIR
search_dirs = [".", TEAM_DIR]

print("Scanning for team photos matching student names...")

matched = 0
for tm in team_members:
    img_id = tm['id']
    name = tm['name'].lower()
    first_name = name.split()[0]
    
    # Skip patron/faculty if they are already svg
    target_jpg = os.path.join(TEAM_DIR, f"{img_id}.jpg")
    target_png = os.path.join(TEAM_DIR, f"{img_id}.png")
    
    found_file = None
    for s_dir in search_dirs:
        for f in os.listdir(s_dir):
            if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
                f_lower = f.lower()
                # Check for match by first name or full name
                if first_name in f_lower or name in f_lower or img_id in f_lower:
                    found_file = os.path.join(s_dir, f)
                    break
        if found_file:
            break
            
    if found_file:
        ext = os.path.splitext(found_file)[1].lower()
        if ext == '.jpeg': ext = '.jpg'
        dest = os.path.join(TEAM_DIR, f"{img_id}{ext}")
        if os.path.abspath(found_file) != os.path.abspath(dest):
            shutil.copy2(found_file, dest)
            print(f"[+] Found {found_file} -> Linked as {dest} ({tm['name']})")
        else:
            print(f"[OK] {dest} is active ({tm['name']})")
        matched += 1

print(f"\nTotal real photos currently linked: {matched}/{len(team_members)}")
print(f"To add photos: Drop the downloaded images into '{TEAM_DIR}' or this project folder and run 'python sync_team_photos.py'!")

