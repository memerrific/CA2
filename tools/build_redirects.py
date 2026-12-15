"""Forwarding pages for addresses from the old Wix site, so links and search results keep working.

Run from the repo root:  python3 tools/build_redirects.py
GitHub Pages serves /services from services.html, so each old address gets a small page that
forwards straight to its new home. These pages are skipped by the sitemap and seo tools.
"""
import os
import sys

sys.path.insert(0, "tools")
from page_template import BASE_URL  # noqa: E402

REDIRECTS = {
    "services.html": "systems.html",
    "tests.html": "systems.html",
    "gallery.html": "case-studies.html",
    "reviews.html": "about.html",
    "service-page/boiler-service.html": "contact.html#enquiry",
    "service-page/service-diagnostics.html": "contact.html#enquiry",
}

TEMPLATE = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Moved | CA2 Heating &amp; Plumbing</title>
    <link rel="canonical" href="{canonical}" />
    <meta http-equiv="refresh" content="0; url={url}" />
    <meta name="robots" content="noindex" />
  </head>
  <body>
    <p>This page has moved to <a href="{url}">{url}</a>.</p>
  </body>
</html>
"""


def main():
    for old, new in REDIRECTS.items():
        folder = os.path.dirname(old)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(old, "w") as f:
            f.write(TEMPLATE.format(url=BASE_URL + new, canonical=BASE_URL + new.split("#")[0]))
    print(f"redirects: {len(REDIRECTS)} pages")


if __name__ == "__main__":
    main()
