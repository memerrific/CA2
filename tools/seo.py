"""Search and AI-answer markup for every page.

Run from the repo root, after any generator:  python3 tools/seo.py
Safe to run repeatedly. It manages:
  - one <!--seo--> block in each page's <head>: icons and JSON-LD
    (business details on the homepage, breadcrumbs, Article for guides);
  - a "Quick answer" box under the lead paragraph of each guide.
Only state facts that are true today (see WEBSITE_ROADMAP.md).
"""
import glob
import html
import json
import re
import subprocess
import sys

sys.path.insert(0, "tools")
from page_template import BASE_URL  # noqa: E402
from site_shared import INSTAGRAM, LINKEDIN, TOWNS  # noqa: E402

BUSINESS_ID = BASE_URL + "#business"

BUSINESS = {
    "@type": ["HVACBusiness", "Plumber"],
    "@id": BUSINESS_ID,
    "name": "CA2 Heating & Plumbing",
    "alternateName": ["CA2 Plumbing", "CA2"],
    "legalName": "CA2 Heating & Plumbing Ltd",
    "description": (
        "Heating engineer and plumber in Sussex. CA2 designs and installs heating systems, "
        "heat pumps, oil boilers, underfloor heating, unvented hot water and plumbing, "
        "with heating designs based on room-by-room heat-loss calculations."
    ),
    "url": BASE_URL,
    "logo": BASE_URL + "assets/icon-512.png",
    "image": BASE_URL + "assets/plant-room-wide.jpg",
    "telephone": "+447507038346",
    "email": "enquiries@ca2plumbing.com",
    "address": {"@type": "PostalAddress", "addressLocality": "Burgess Hill", "addressRegion": "West Sussex", "addressCountry": "GB"},
    "foundingDate": "2019",
    "founder": {"@type": "Person", "name": "Callum Anscombe", "jobTitle": "Founder", "sameAs": [LINKEDIN]},
    "areaServed": [
        {"@type": "AdministrativeArea", "name": "West Sussex"},
        {"@type": "AdministrativeArea", "name": "East Sussex"},
    ] + [{"@type": "City", "name": html.unescape(name)} for _, name in TOWNS],
    "knowsAbout": [
        "Heat pump design and installation", "Room-by-room heat-loss calculations",
        "Oil boiler servicing and replacement", "Underfloor heating", "Unvented hot water cylinders",
        "Weather compensation", "Radiator and pipe sizing", "Water pressure and flow",
        "Plumbing", "Bathroom and kitchen plumbing", "MVHR ventilation",
    ],
    "hasCredential": [
        {"@type": "EducationalOccupationalCredential", "name": "Level 3 Award in the Installation and Maintenance of Heat Pump Systems", "recognizedBy": {"@type": "Organization", "name": "BPEC"}},
        {"@type": "EducationalOccupationalCredential", "name": "OFTEC oil heating competence", "recognizedBy": {"@type": "Organization", "name": "OFTEC"}},
        {"@type": "EducationalOccupationalCredential", "name": "Water Regulations & Byelaws (WRWB)", "recognizedBy": {"@type": "Organization", "name": "BPEC"}},
        {"@type": "EducationalOccupationalCredential", "name": "Vented and Unvented Hot Water Storage Systems (G3)", "recognizedBy": {"@type": "Organization", "name": "BPEC"}},
        {"@type": "EducationalOccupationalCredential", "name": "Modern System Design for Heating and Renewables", "recognizedBy": {"@type": "Organization", "name": "Heat Geek"}},
    ],
    "sameAs": [INSTAGRAM, LINKEDIN],
}

PUBLISHER = {"@type": "Organization", "@id": BUSINESS_ID, "name": "CA2 Heating & Plumbing",
             "logo": {"@type": "ImageObject", "url": BASE_URL + "assets/icon-512.png"}}

ICONS = (
    '<link rel="icon" href="favicon.ico" sizes="any">'
    '<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">'
    '<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">'
    '<meta name="theme-color" content="#0c1920">'
)

# Direct two-to-three sentence answers to the question each guide asks.
# Keep them consistent with the guide body.
QUICK_ANSWERS = {
    "blog-combi-conversion": "Switching to a combi removes the hot-water cylinder and loft tanks, and heats water only when a tap is opened. Expect a few seconds' wait for hot water and one strong outlet at a time. Homes with several bathrooms or a weak mains supply are often better with a cylinder, so measure the incoming flow and pressure first.",
    "blog-combi-or-cylinder": "A combi suits smaller homes with one bathroom and a good mains supply, where hot water is rarely needed in two places at once. An unvented cylinder suits homes with two or more bathrooms, because it stores hot water at mains pressure for several outlets together. Measuring the incoming mains flow and pressure settles the choice.",
    "blog-combi-pressure": "Usually not by itself. A combi delivers hot water at whatever pressure and flow the mains supply provides, so a weak supply still gives a weak shower. If the mains supply is good, a combi can feel stronger than an old gravity-fed system; if it is poor, the supply needs improving first.",
    "blog-dynamic-trvs": "Dynamic (self-balancing) radiator valves hold each radiator to a set flow, so the system stays balanced as other valves open and close. They help where some radiators heat quickly while others stay lukewarm, and they suit heat pumps and condensing boilers. They can't fix undersized pipework or radiators that are too small for the room.",
    "blog-heat-loss-calculations": "A room-by-room heat-loss calculation works out how much heat each room loses on a cold day, so radiators, underfloor heating and the heat source can be sized to match. Without it, systems are often oversized or leave some rooms cold. It matters most for heat pumps, which run at lower temperatures.",
    "blog-heat-pump-ready": "A home is heat-pump ready when each room's radiators or underfloor heating can deliver enough heat at a low flow temperature, the pipework can carry the higher flow a heat pump needs, and there is room for a hot-water cylinder. A room-by-room heat-loss calculation shows what, if anything, needs upgrading.",
    "blog-how-combi-boilers-work": "A combi boiler uses one burner for two jobs. With the heating on, it pumps hot water round the radiators; when a hot tap opens, a diverter valve sends the heat to a plate heat exchanger that heats mains water on demand. Hot water takes priority, so the radiators pause while a tap runs.",
    "blog-how-heat-pumps-work": "An air source heat pump uses a refrigerant cycle to collect heat from the outdoor air and raise it to a useful temperature for radiators and hot water. It uses electricity to move heat rather than make it, giving around three units of heat or more for each unit of electricity. It is most efficient at low flow temperatures, so system design matters.",
    "blog-mvhr": "MVHR (mechanical ventilation with heat recovery) continuously extracts stale air from kitchens and bathrooms and supplies fresh, filtered air to living rooms and bedrooms. A heat exchanger passes most of the heat from the outgoing air to the incoming air, so the home gets fresh air without the heat loss of open windows. It suits well-insulated, airtight homes.",
    "blog-oil-boiler-service": "A proper oil boiler service takes the burner apart, replaces the nozzle, cleans the filters, electrodes and heat exchanger, checks the tank and oil supply, then proves clean combustion with a flue gas analyser. It usually takes around one and a half to two hours and should be done every year.",
    "blog-pipe-sizing": "Heat pumps carry heat with a lot of water at a small temperature drop, around 5 °C against about 20 °C for a typical boiler, so they need roughly four times the flow. Pipes that were fine for a boiler can be too small. The main circuits are often upsized, while many radiator branches can stay.",
    "blog-radiator-sizing": "Sometimes, but not all of them. A heat pump runs the water cooler than a boiler, so each radiator gives out noticeably less heat. A room-by-room heat-loss calculation shows which radiators are already big enough and which need upgrading.",
    "blog-system-cleaning": "It may, if radiators are cold at the bottom, the boiler is noisy, the house is slow to heat or the water is black when you bleed a radiator. Sludge restricts flow and wears pumps and boilers. The cleaning method should follow a diagnosis, and a filter and inhibitor protect the system afterwards.",
    "blog-underfloor-heating": "Both floor types work. In a screeded floor the pipes are buried in screed, which stores heat and gives steady warmth but responds slowly. In a suspended timber floor the pipes sit in spreader plates or boards, which respond faster but need careful design to deliver enough heat. The method should follow the floor construction and each room's heat loss.",
    "blog-unvented-conversion": "An unvented cylinder is fed straight from the mains, so it gives strong, balanced showers throughout the house without loft tanks or shower pumps, while still storing hot water for several outlets at once. It needs a good mains flow and pressure, a G3-qualified installer and an annual service.",
    "blog-water-pressure-boosting": "Start by measuring the pressure and the flow at the incoming supply, because they describe different problems. Restricted internal pipework can often be upgraded; a weak supply may need an accumulator tank, or a break tank and booster set for larger demand. The right fix follows the measurements.",
    "blog-weather-compensation": "Weather compensation uses an outdoor sensor to lower the heating water temperature in mild weather and raise it when it is cold. The heating curve sets that relationship. Running cooler and steadier makes heat pumps and condensing boilers more efficient and keeps rooms more even, but the curve has to be set up for the house.",
}

SEO_RE = re.compile(r"<!--seo-->.*?<!--/seo-->", re.S)
QA_RE = re.compile(r"<!--qa-->.*?<!--/qa-->", re.S)
OLD_BUSINESS_RE = re.compile(r'\s*<script type="application/ld\+json">\s*\{"@context":"https://schema.org","@type":\["Plumber","HomeAndConstructionBusiness"\].*?</script>', re.S)


def git_dates(path):
    out = subprocess.run(["git", "log", "--format=%cs", "--", path], capture_output=True, text=True).stdout.split()
    return (out[-1], out[0]) if out else (None, None)


def text(fragment):
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def breadcrumbs(s):
    m = re.search(r'<nav class="breadcrumb[^"]*"[^>]*>(.*?)</nav>', s, re.S)
    if not m:
        return None
    items = []
    for href, link_label, span_label in re.findall(r'<a href="([^"]+)">(.*?)</a>|<span>([^<]*)</span>', m.group(1)):
        label = link_label or span_label
        if label.strip() in ("", "/"):
            continue
        url = BASE_URL if href == "index.html" else (BASE_URL + href if href else None)
        item = {"@type": "ListItem", "position": len(items) + 1, "name": text(label)}
        if url:
            item["item"] = url
        items.append(item)
    return {"@type": "BreadcrumbList", "itemListElement": items} if len(items) > 1 else None


def article(page, s):
    if '"@type": "Article"' in s or '"@type":"Article"' in s:
        return None
    h1 = re.search(r"<h1>(.*?)</h1>", s, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', s)
    img = re.search(r'<article class="guide.*?<img[^>]*src="([^"]+)"', s, re.S)
    published, modified = git_dates(page)
    data = {
        "@type": "Article",
        "headline": text(h1.group(1)).rstrip("."),
        "description": html.unescape(desc.group(1)) if desc else "",
        "author": {"@type": "Organization", "@id": BUSINESS_ID, "name": "CA2 Heating & Plumbing"},
        "publisher": PUBLISHER,
        "mainEntityOfPage": BASE_URL + page,
    }
    if img:
        data["image"] = BASE_URL + img.group(1)
    if published:
        data["datePublished"], data["dateModified"] = published, modified
    return data


def main():
    for page in sorted(glob.glob("*.html")):
        s = open(page, encoding="utf-8").read()
        if 'http-equiv="refresh"' in s:
            continue  # forwarding page for an old address
        slug = page[:-5]
        graph = []
        if page == "index.html":
            s = OLD_BUSINESS_RE.sub("", s)
            graph.append(BUSINESS)
            graph.append({"@type": "WebSite", "name": "CA2 Heating & Plumbing", "url": BASE_URL, "publisher": {"@id": BUSINESS_ID}})
        crumbs = breadcrumbs(s)
        if crumbs:
            graph.append(crumbs)
        if slug in QUICK_ANSWERS:
            a = article(page, SEO_RE.sub("", s))
            if a:
                graph.append(a)
        block = "<!--seo-->" + ICONS
        if graph:
            block += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"
        block += "<!--/seo-->"
        s = SEO_RE.sub("", s)
        s = s.replace("</head>", block + "</head>", 1)

        if slug in QUICK_ANSWERS:
            s = QA_RE.sub("", s)
            qa = f'<!--qa--><div class="quick-answer"><strong>Quick answer</strong><p>{html.escape(QUICK_ANSWERS[slug], quote=False)}</p></div><!--/qa-->'
            s, n = re.subn(r'(<p class="guide-lead">.*?</p>)', r"\1" + qa.replace("\\", "\\\\"), s, count=1, flags=re.S)
            if not n:
                print("no guide-lead in", page)
        open(page, "w", encoding="utf-8").write(s)
    print("seo: done")


if __name__ == "__main__":
    main()
