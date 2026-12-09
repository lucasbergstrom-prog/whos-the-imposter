"""Download the Google Fonts the game uses and bundle them so the app works offline."""
import re, sys, urllib.request, pathlib
html_path = pathlib.Path(sys.argv[1])
fonts_dir = html_path.parent / "fonts"
fonts_dir.mkdir(exist_ok=True)
html = html_path.read_text(encoding="utf-8")
m = re.search(r'<link rel="stylesheet" href="(https://fonts\.googleapis\.com/[^"]+)">', html)
if not m:
    sys.exit("no font link found")
ua = {"User-Agent": "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/124.0 Mobile Safari/537.36"}
css = urllib.request.urlopen(urllib.request.Request(m.group(1).replace("&amp;", "&"), headers=ua)).read().decode()
for i, url in enumerate(dict.fromkeys(re.findall(r"url\((https://[^)]+)\)", css))):
    name = f"f{i}.woff2"
    (fonts_dir / name).write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=ua)).read())
    css = css.replace(url, "fonts/" + name)
html = html.replace(m.group(0), "<style>\n" + css + "\n</style>")
html = re.sub(r'<link rel="preconnect"[^>]*>\n?', "", html)
html_path.write_text(html, encoding="utf-8")
print("bundled", len(list(fonts_dir.iterdir())), "font files")
