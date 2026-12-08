#!/usr/bin/env python3
"""
Baut die statische Website aus den Inhalten in _build/pages/.

Aufruf (im Projektordner):   python3 _build/build.py

Jede Datei in _build/pages/ enthält nur den Hauptinhalt (<main>) einer Seite.
Deutsch liegt in _build/pages/, Englisch in _build/pages/en/ und wird nach /en/ gebaut.
Kopf, Navigation, Sprachschalter und Fußbereich kommen aus dieser Datei, damit sie überall gleich sind.
Zentrale Einstellungen (Shop-Link, Kontakt, Domain) stehen gleich hier unten.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = Path(__file__).resolve().parent / "pages"

# ---------------------------------------------------------------- Einstellungen
SITE_URL = "https://www.priska-jessberger.com"
SHOP_URL = "https://myablefy.com/s/priska-jessberger"
EMAIL = "kontakt@priska-jessberger.com"
PHONE_DISPLAY = "+49 1515 4143690"
PHONE_LINK = "+4915154143690"

LANGS = ["de", "en"]

# Seiten: Schlüssel, Dateiname je Sprache, Titel, Beschreibung, Bild
# Die Quelle liegt in _build/pages/<datei> (de) bzw. _build/pages/en/<datei> (en).
PAGES = [
    {
        "key": "start",
        "file": {"de": "index.html", "en": "index.html"},
        "title": {
            "de": "Priska Jessberger | Bewegung in Harmonie | Personal Training und ganzheitliche Schmerzkompetenz",
            "en": "Priska Jessberger | Movement in Harmony | Personal training and holistic pain competence",
        },
        "description": {
            "de": "Sporttherapeutisches Personal Training, Pilates und ganzheitliche Schmerzkompetenz: Priska Jessberger begleitet dich zu mehr Kraft, Beweglichkeit und Vertrauen in deinen Körper. Persönlich, im Health Club und online.",
            "en": "Sports therapy based personal training, Pilates and holistic pain competence: Priska Jessberger helps you build strength, mobility and trust in your body. In person, in the Health Club and online.",
        },
        "image": "assets/img/studio-lunge-arms.jpg",
    },
    {
        "key": "ueber-mich",
        "file": {"de": "ueber-mich.html", "en": "about.html"},
        "title": {
            "de": "Über mich | Priska Jessberger | Sporttherapie, Pilates und Schmerzkompetenz",
            "en": "About me | Priska Jessberger | Sports therapy, Pilates and pain competence",
        },
        "description": {
            "de": "Vom Sport- und Tanzstudium über Pilates bis zur Sporttherapie und ganzheitlichen Schmerzkompetenz: Priskas Weg und warum sie sich auch mit 100 noch gut in ihrem Körper fühlen möchte.",
            "en": "From studying sport and dance to Pilates, sports therapy and holistic pain competence: Priska's path and why she wants to feel good in her body at 100.",
        },
        "image": "assets/img/priska-garten.jpg",
    },
    {
        "key": "personal-training",
        "file": {"de": "personal-training.html", "en": "personal-training.html"},
        "title": {
            "de": "Personal Training und 1:1 Begleitung | Priska Jessberger",
            "en": "Personal training and 1:1 support | Priska Jessberger",
        },
        "description": {
            "de": "Personal Training bei Schmerzen, Verspannungen oder nach Verletzungen: funktionelle Bewegungsanalyse, Pilates, Faszientechniken und gezielte Kräftigung. Individuell begleitet von Priska Jessberger.",
            "en": "Personal training for pain, tension or after injury: functional movement analysis, Pilates, fascia techniques and targeted strengthening. Individually guided by Priska Jessberger.",
        },
        "image": "assets/img/portrait-warrior.jpg",
    },
    {
        "key": "health-club",
        "file": {"de": "health-club.html", "en": "health-club.html"},
        "title": {
            "de": "Health Club | Live-Bewegung in kleinen Gruppen | Priska Jessberger",
            "en": "Health Club | Live movement in small groups | Priska Jessberger",
        },
        "description": {
            "de": "Der Health Club in Kooperation mit der Healing Humans Academy: Live-Bewegungseinheiten mit maximal acht Teilnehmenden, persönlicher Bewegungsanalyse und individuellen Korrekturen.",
            "en": "The Health Club in cooperation with the Healing Humans Academy: live movement sessions with no more than eight participants, a personal movement analysis and individual corrections.",
        },
        "image": "assets/img/studio-warrior.jpg",
    },
    {
        "key": "onlinekurse",
        "file": {"de": "onlinekurse.html", "en": "online-courses.html"},
        "title": {
            "de": "Onlinekurse | Flexibel trainieren und sofort starten | Priska Jessberger",
            "en": "Online courses | Train flexibly and start right away | Priska Jessberger",
        },
        "description": {
            "de": "Onlinekurse, Minikurse und Aufzeichnungen von Priska Jessberger: flexibel nutzbar, ohne feste Termine und direkt nach dem Kauf verfügbar. Für Rücken, Beweglichkeit, Kraft und Körperwahrnehmung.",
            "en": "Online courses, mini courses and recordings by Priska Jessberger: flexible, with no fixed dates and available right after purchase. For your back, mobility, strength and body awareness.",
        },
        "image": "assets/img/seated-reach.jpg",
    },
    {
        "key": "kundenstimmen",
        "file": {"de": "kundenstimmen.html", "en": "testimonials.html"},
        "title": {
            "de": "Kundenstimmen | Erfahrungen mit Priska Jessberger",
            "en": "Testimonials | Experiences with Priska Jessberger",
        },
        "description": {
            "de": "Wie Menschen die Zusammenarbeit mit Priska Jessberger erleben: Erfahrungsberichte aus Personal Training und Bewegungsbegleitung.",
            "en": "How people experience working with Priska Jessberger: testimonials from personal training and movement support.",
        },
        "image": "assets/img/priska-strand.jpg",
    },
    {
        "key": "impressum",
        "file": {"de": "impressum.html", "en": "legal-notice.html"},
        "title": {"de": "Impressum | Priska Jessberger", "en": "Legal notice | Priska Jessberger"},
        "description": {
            "de": "Impressum von Priska Jessberger, Bewegung in Harmonie.",
            "en": "Legal notice of Priska Jessberger, Movement in Harmony.",
        },
        "noindex": True,
    },
    {
        "key": "datenschutz",
        "file": {"de": "datenschutz.html", "en": "privacy.html"},
        "title": {"de": "Datenschutz | Priska Jessberger", "en": "Privacy policy | Priska Jessberger"},
        "description": {
            "de": "Datenschutzerklärung von Priska Jessberger, Bewegung in Harmonie.",
            "en": "Privacy policy of Priska Jessberger, Movement in Harmony.",
        },
        "noindex": True,
    },
]
BY_KEY = {p["key"]: p for p in PAGES}

# Hauptnavigation: die Bereiche aus dem Briefing (Start = Logo)
NAV_KEYS = ["ueber-mich", "personal-training", "health-club", "onlinekurse", "kundenstimmen"]

# Alle Texte rund um Kopf und Fuß, je Sprache
UI = {
    "de": {
        "locale": "de_DE",
        "nav": {"ueber-mich": "Über mich", "personal-training": "Personal Training", "health-club": "Health Club",
                "onlinekurse": "Onlinekurse", "kundenstimmen": "Kundenstimmen"},
        "skip": "Zum Inhalt springen",
        "tag": "Bewegung in Harmonie",
        "home_label": "Priska Jessberger, Bewegung in Harmonie, zur Startseite",
        "menu": "Menü", "close": "Schließen",
        "main_nav": "Hauptnavigation",
        "ext_note": " (öffnet den Ablefy-Shop in neuem Tab)",
        "claim_q": "Wie möchtest du dich <em>mit 100</em> fühlen?",
        "claim": "Bewegung verstehen. Körper stärken.<br>Lebensqualität entwickeln.",
        "h_offers": "Angebote", "h_explore": "Entdecken", "h_contact": "Kontakt",
        "lang_label": "Sprache wählen",
        "mail_first": "Anfrage%20Erstgespr%C3%A4ch",
        "mail_hc": "Interesse%20am%20Health%20Club",
    },
    "en": {
        "locale": "en_GB",
        "nav": {"ueber-mich": "About me", "personal-training": "Personal Training", "health-club": "Health Club",
                "onlinekurse": "Online courses", "kundenstimmen": "Testimonials"},
        "skip": "Skip to content",
        "tag": "Movement in Harmony",
        "home_label": "Priska Jessberger, Movement in Harmony, to the home page",
        "menu": "Menu", "close": "Close",
        "main_nav": "Main navigation",
        "ext_note": " (opens the Ablefy shop in a new tab)",
        "claim_q": "How do you want to feel <em>at 100</em>?",
        "claim": "Understand movement. Strengthen your body.<br>Develop quality of life.",
        "h_offers": "Offers", "h_explore": "Explore", "h_contact": "Contact",
        "lang_label": "Choose language",
        "mail_first": "Request%20for%20a%20first%20conversation",
        "mail_hc": "Interest%20in%20the%20Health%20Club",
    },
}

# ---------------------------------------------------------------- Bausteine
ICON_ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICON_EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
RINGS = ('<svg class="rings" viewBox="0 0 600 600" aria-hidden="true" focusable="false">'
         '<circle class="r1" cx="250" cy="220" r="150"/>'
         '<circle class="r2" cx="200" cy="340" r="170"/>'
         '<circle class="r3" cx="370" cy="350" r="200"/></svg>')
SHOP_ATTR = f'href="{SHOP_URL}" target="_blank" rel="noopener"'


def ext_note(lang):
    return f'<span class="visually-hidden">{UI[lang]["ext_note"]}</span>'


def tokens(lang):
    t = UI[lang]
    return {
        "{{ARROW}}": ICON_ARROW,
        "{{EXT}}": ICON_EXT,
        "{{RINGS}}": RINGS,
        "{{SHOP_URL}}": SHOP_URL,
        "{{SHOP_ATTR}}": SHOP_ATTR,
        "{{EXT_NOTE}}": ext_note(lang),
        "{{EMAIL}}": EMAIL,
        "{{PHONE}}": PHONE_DISPLAY,
        "{{PHONE_LINK}}": PHONE_LINK,
        "{{MAILTO_ERSTGESPRAECH}}": f"mailto:{EMAIL}?subject={t['mail_first']}",
        "{{MAILTO_HEALTHCLUB}}": f"mailto:{EMAIL}?subject={t['mail_hc']}",
    }


def out_path(page, lang):
    """Pfad der fertigen Datei relativ zum Projektordner."""
    f = page["file"][lang]
    return f if lang == "de" else f"en/{f}"


def url(page, lang):
    p = out_path(page, lang)
    if p.endswith("index.html"):
        p = p[: -len("index.html")]
    return f"{SITE_URL}/{p}"


def href(key, lang):
    """Link auf eine Seite derselben Sprache (alle Seiten einer Sprache liegen im selben Ordner)."""
    return BY_KEY[key]["file"][lang]


def lang_switch(page, lang):
    """Schieber DE | EN. Verlinkt jeweils auf dieselbe Seite in der anderen Sprache."""
    prefix = "" if lang == "de" else "../"
    links = []
    for l in LANGS:
        target = prefix + out_path(page, l)
        cur = ' aria-current="true"' if l == lang else ""
        full = "Deutsch" if l == "de" else "English"
        links.append(f'<a href="{target}" hreflang="{l}" lang="{l}"{cur} data-lang="{l}">'
                     f'<span aria-hidden="true">{l.upper()}</span><span class="visually-hidden">{full}</span></a>')
    return (f'<nav class="lang-switch" data-active="{lang}" aria-label="{UI[lang]["lang_label"]}">'
            f'<span class="lang-switch-thumb" aria-hidden="true"></span>{"".join(links)}</nav>')


def header(page, lang, prefix):
    t = UI[lang]
    active = page["key"]
    items = []
    for key in NAV_KEYS:
        cur = ' aria-current="page"' if key == active else ""
        items.append(f'<li><a href="{href(key, lang)}"{cur}>{t["nav"][key]}</a></li>')
    items.append(f'<li><a class="nav-shop" {SHOP_ATTR}>Shop {ICON_EXT}{ext_note(lang)}</a></li>')
    home_cur = ' aria-current="page"' if active == "start" else ""
    return f"""<a class="skip-link" href="#inhalt">{t['skip']}</a>
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="{href('start', lang)}"{home_cur} aria-label="{t['home_label']}">
      <img src="{prefix}assets/img/logo-mark.png" alt="" width="44" height="44">
      <span class="brand-text"><span class="brand-name">Priska Jessberger</span><span class="brand-tag">{t['tag']}</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="main-nav" data-label-open="{t['menu']}" data-label-close="{t['close']}">
      <span class="nav-toggle-label">{t['menu']}</span>
      <span class="nav-toggle-icon" aria-hidden="true"><span></span><span></span></span>
    </button>
    <nav class="main-nav" id="main-nav" aria-label="{t['main_nav']}">
      <ul>
        {chr(10).join('        ' + i for i in items).strip()}
      </ul>
    </nav>
  </div>
</header>"""


def footer(page, lang, prefix):
    t = UI[lang]
    n = t["nav"]
    legal = {"de": ("Impressum", "Datenschutz"), "en": ("Legal notice", "Privacy")}[lang]
    return f"""<footer class="site-footer">
  <div class="container">
    <p class="footer-claim">{t['claim_q']}</p>
    <div class="footer-grid">
      <div>
        <div class="footer-brand"><img src="{prefix}assets/img/logo-mark.png" alt="" width="40" height="40"><span>Priska Jessberger</span></div>
        <p>{t['claim']}</p>
      </div>
      <div>
        <h2>{t['h_offers']}</h2>
        <ul>
          <li><a href="{href('personal-training', lang)}">{n['personal-training']}</a></li>
          <li><a href="{href('health-club', lang)}">{n['health-club']}</a></li>
          <li><a href="{href('onlinekurse', lang)}">{n['onlinekurse']}</a></li>
          <li><a {SHOP_ATTR}>Shop ↗{ext_note(lang)}</a></li>
        </ul>
      </div>
      <div>
        <h2>{t['h_explore']}</h2>
        <ul>
          <li><a href="{href('ueber-mich', lang)}">{n['ueber-mich']}</a></li>
          <li><a href="{href('kundenstimmen', lang)}">{n['kundenstimmen']}</a></li>
        </ul>
      </div>
      <div id="kontakt">
        <h2>{t['h_contact']}</h2>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> Priska Jessberger · {t['tag']}</span>
      <ul>
        <li><a href="{href('impressum', lang)}">{legal[0]}</a></li>
        <li><a href="{href('datenschutz', lang)}">{legal[1]}</a></li>
      </ul>
      {lang_switch(page, lang)}
    </div>
  </div>
</footer>"""


def json_ld(lang):
    de = lang == "de"
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "@id": f"{SITE_URL}/#priska",
                "name": "Priska Jessberger",
                "jobTitle": "Bewegungs- und Sporttherapeutin, Pilates-Trainerin" if de else "Movement and sports therapist, Pilates trainer",
                "url": SITE_URL,
                "image": f"{SITE_URL}/assets/img/portrait-warrior.jpg",
                "knowsAbout": ["Ganzheitliche Schmerzkompetenz", "Sporttherapie", "Pilates",
                               "Funktionelles Krafttraining", "Faszien", "Beckenbodentraining",
                               "Rückentraining", "Beweglichkeit"] if de else
                              ["Holistic pain competence", "Sports therapy", "Pilates",
                               "Functional strength training", "Fascia", "Pelvic floor training",
                               "Back training", "Mobility"],
            },
            {
                "@type": "ProfessionalService",
                "@id": f"{SITE_URL}/#angebot",
                "name": "Priska Jessberger, Bewegung in Harmonie",
                "slogan": "Bewegung verstehen. Körper stärken. Lebensqualität entwickeln." if de else
                          "Understand movement. Strengthen your body. Develop quality of life.",
                "url": SITE_URL,
                "email": EMAIL,
                "telephone": PHONE_DISPLAY,
                "availableLanguage": ["de", "en"],
                "address": {"@type": "PostalAddress", "streetAddress": "Roethestraße 13",
                            "postalCode": "79312", "addressLocality": "Emmendingen", "addressCountry": "DE"},
                "founder": {"@id": f"{SITE_URL}/#priska"},
                "logo": f"{SITE_URL}/assets/img/logo-mark.png",
            },
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def render(page, lang):
    src = PAGES_DIR / page["file"][lang] if lang == "de" else PAGES_DIR / "en" / page["file"][lang]
    body = src.read_text(encoding="utf-8")
    for k, v in tokens(lang).items():
        body = body.replace(k, v)
    prefix = "" if lang == "de" else "../"
    if prefix:
        body = body.replace('src="assets/', f'src="{prefix}assets/')
    canonical = url(page, lang)
    image = f"{SITE_URL}/{page.get('image', 'assets/img/studio-lunge-arms.jpg')}"
    robots = '<meta name="robots" content="noindex, follow">' if page.get("noindex") else ""
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{url(page, l)}">' for l in LANGS)
    alternates += f'\n<link rel="alternate" hreflang="x-default" href="{url(page, "de")}">'
    other = [l for l in LANGS if l != lang][0]
    ld = json_ld(lang) if page["key"] == "start" else ""
    title, desc = page["title"][lang], page["description"][lang]
    return f"""<!DOCTYPE html>
<html lang="{lang}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canonical}">
{alternates}
<meta name="theme-color" content="#f8f3ee">
<meta property="og:type" content="website">
<meta property="og:locale" content="{UI[lang]['locale']}">
<meta property="og:locale:alternate" content="{UI[other]['locale']}">
<meta property="og:site_name" content="Priska Jessberger, {UI[lang]['tag']}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{image}">
<link rel="icon" type="image/png" href="{prefix}assets/img/favicon.png">
<link rel="preload" href="{prefix}assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/css/styles.css">
<script src="{prefix}assets/js/main.js" defer></script>
{ld}
</head>
<body>
{header(page, lang, prefix)}
<main id="inhalt">
{body}
</main>
{footer(page, lang, prefix)}
</body>
</html>
"""


def main():
    (ROOT / "en").mkdir(exist_ok=True)
    for lang in LANGS:
        for page in PAGES:
            (ROOT / out_path(page, lang)).write_text(render(page, lang), encoding="utf-8")
            print("✓", out_path(page, lang))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in PAGES:
        if p.get("noindex"):
            continue
        for lang in LANGS:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(p, l)}"/>' for l in LANGS)
            sm.append(f"  <url><loc>{url(p, lang)}</loc>{alts}</url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    print("✓ sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
