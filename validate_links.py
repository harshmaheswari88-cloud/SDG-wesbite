import re, os

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Check all src and href references
srcs = re.findall(r'src=["\']([^"\']+)["\']', html)
hrefs = re.findall(r'href=["\']([^"\']+)["\']', html)

print("Checking src references:")
for s in srcs:
    if s.startswith("http"):
        continue
    exists = os.path.exists(s)
    print(f"  [{'✓' if exists else '✗'}] {s}")

print("\nChecking local href references (assets, docs, css):")
for h in hrefs:
    if h.startswith("http") or h.startswith("#") or h.startswith("mailto:"):
        continue
    exists = os.path.exists(h)
    print(f"  [{'✓' if exists else '✗'}] {h}")

