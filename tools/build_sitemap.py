"""Rebuild sitemap.xml from the HTML pages in the repo root.

Run from the repo root:  python3 tools/build_sitemap.py
Change SITE_URL when the site moves to the final domain, then re-run.
lastmod comes from each page's last git commit date.
"""
import glob
import subprocess

SITE_URL = "https://memerrific.github.io/CA2/"
# Pages that should not appear in search results.
EXCLUDE = {"404.html", "thank-you.html"}


def last_modified(path):
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", path],
        capture_output=True, text=True,
    ).stdout.strip()
    return out or None


def main():
    pages = sorted(p for p in glob.glob("*.html") if p not in EXCLUDE)
    # Homepage first, then the rest alphabetically.
    pages.remove("index.html")
    pages.insert(0, "index.html")
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for page in pages:
        loc = SITE_URL if page == "index.html" else SITE_URL + page
        date = last_modified(page)
        lastmod = f"<lastmod>{date}</lastmod>" if date else ""
        lines.append(f"  <url><loc>{loc}</loc>{lastmod}</url>")
    lines.append("</urlset>")
    with open("sitemap.xml", "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"sitemap.xml: {len(pages)} pages")


if __name__ == "__main__":
    main()
