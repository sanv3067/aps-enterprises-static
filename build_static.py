"""Generate static public pages. Run from the project root."""
from pathlib import Path
from flask import Flask, render_template
import shutil
from urllib.parse import quote
import os

app = Flask(__name__)

app.add_url_rule(
    "/",
    endpoint="home",
    view_func=lambda: ""
)
app.add_url_rule(
    "/projects/<category>",
    endpoint="project_gallery",
    view_func=lambda category: ""
)
root = Path(__file__).resolve().parent
dest = root / "public"
categories = {"electrical":"Electrical Works","fabrication":"Fabrication Works",
              "flooring":"Flooring Works","interior":"Interior Works","wallpaper":"Wallpaper Works"}
backend = os.environ.get("BACKEND_URL", "https://aps-enterprises.onrender.com").rstrip("/")
with app.test_request_context("/"):
    for folder, title in categories.items():
        photos = sorted(p.name for p in (root/"static/images/projects"/folder).iterdir()
                        if p.is_file() and p.suffix.lower() in (".jpg",".jpeg",".png",".webp"))
        html = render_template("project_gallery.html", title=title, photos=photos, category=folder)
        html = html.replace('href="/"', 'href="../../index.html"')
        target = dest/"projects"/folder/"index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        # Flask static URLs are relative to the site root.
        html = html.replace('"/static/', '"../../static/')
        target.write_text(html, encoding="utf-8")
    projects = {title:[f"images/projects/{folder}/{p.name}" for p in
        sorted((root/"static/images/projects"/folder).iterdir())
        if p.is_file() and p.suffix.lower() in (".jpg",".jpeg",".png",".webp")]
        for folder,title in categories.items()}
    html = render_template("index.html", projects=projects)
    html = html.replace('action="/enquiry"', f'action="{backend}/enquiry"')
    for folder in categories:
        html = html.replace(f'href="/projects/{folder}"', f'href="projects/{folder}/index.html"')
    (dest/"index.html").write_text(html, encoding="utf-8")
shutil.copytree(root/"static", dest/"static", dirs_exist_ok=True)
print("Static site generated:", dest)
