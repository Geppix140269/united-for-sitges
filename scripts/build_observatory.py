#!/usr/bin/env python3
"""Build the public, bilingual Observatory from reviewed original notes."""
import datetime as dt
import html
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://unitedforsitges.com"
COPY = {
    "en": {
        "name": "Sitges Observatory", "home": "Home", "community": "Community",
        "elections": "Elections 2027", "skip": "Skip to content", "read": "Read the article →",
        "intro": "Local decisions. Everyday life. Questions worth following.",
        "description": "Independent explainers about Sitges, with sources and a place for different perspectives. Articles in English and Catalan.",
        "note": "We separate documented facts, attributed views and our analysis. Proposals are distinguished from approved decisions and delivery. We welcome perspectives from across the community and apply the same standards to every political group.",
        "published": "Published", "updated": "Last checked", "by": "United for Sitges editorial team",
        "sources": "Sources", "contents": "In this article", "illustration": "Illustration · United for Sitges",
        "discuss": "Discuss this on Facebook", "follow": "Follow United for Sitges on Facebook", "instagram": "Follow us on Instagram", "follow_us": "Follow us on", "back": "← All Observatory articles",
        "method": "How we work", "method_text": "Each article links to the sources we checked and explains what remains uncertain. Our questions invite evidence and different experiences. This is independent civic information, without party endorsements or assumptions about anyone’s political views.",
        "correction": "Have a correction or a source we have missed? Email", "footer": "Independent civic information for everyone who calls Sitges home. Not affiliated with the Town Hall or any political party.",
        "privacy": "Privacy", "no_posts": "No articles have been published yet."
    },
    "ca": {
        "name": "Observatori de Sitges", "home": "Inici", "community": "Comunitat",
        "elections": "Eleccions 2027", "skip": "Ves al contingut", "read": "Llegeix l’article →",
        "intro": "Decisions locals. Vida quotidiana. Preguntes que val la pena seguir.",
        "description": "Informació independent sobre Sitges, amb fonts i espai per a perspectives diverses. Articles en anglès i català.",
        "note": "Separem els fets documentats, les opinions atribuïdes i la nostra anàlisi. Distingim les propostes de les decisions aprovades i de la seva execució. Acollim perspectives diverses de la comunitat i apliquem els mateixos criteris a tots els grups polítics.",
        "published": "Publicat", "updated": "Darrera comprovació", "by": "Equip editorial d’Units per Sitges",
        "sources": "Fonts", "contents": "En aquest article", "illustration": "Il·lustració · Units per Sitges",
        "discuss": "Comenta-ho a Facebook", "follow": "Segueix Units per Sitges a Facebook", "instagram": "Segueix-nos a Instagram", "follow_us": "Segueix-nos a", "back": "← Tots els articles de l’Observatori",
        "method": "Com treballem", "method_text": "Cada article enllaça les fonts consultades i explica què queda per aclarir. Les nostres preguntes conviden a aportar proves i experiències diverses. Fem informació cívica independent, sense donar suport a partits ni pressuposar les opinions polítiques de ningú.",
        "correction": "Tens una correcció o una font que no hem tingut en compte? Escriu a", "footer": "Informació cívica independent per a tothom qui viu a Sitges. Sense vinculació amb l’Ajuntament ni amb cap partit polític.",
        "privacy": "Privacitat", "no_posts": "Encara no s’ha publicat cap article."
    }
}
FOOTER_SOCIAL = '<p class="footer-social" style="margin:14px 0 0;display:flex;gap:8px;flex-wrap:wrap;align-items:center"><span>{label}</span><a href="https://www.facebook.com/profile.php?id=61596354068506" style="color:inherit;border:1px solid currentColor;border-radius:99px;padding:3px 12px;text-decoration:none;font-weight:700">Facebook</a><a href="https://www.instagram.com/u4sitges/" style="color:inherit;border:1px solid currentColor;border-radius:99px;padding:3px 12px;text-decoration:none;font-weight:700">Instagram</a><a href="https://chat.whatsapp.com/GgnqjM61goU9cQhOYdmTPS" style="color:inherit;border:1px solid currentColor;border-radius:99px;padding:3px 12px;text-decoration:none;font-weight:700">WhatsApp</a></p>'
INSTAGRAM_URL = "https://www.instagram.com/u4sitges/"
# Optional per-article languages: rendered only for articles that include them, with no listing page of their own.
EXTRA = {
    "es": {
        "name": "Observatorio de Sitges", "home": "Inicio", "community": "Comunidad",
        "elections": "Elecciones 2027", "skip": "Ir al contenido",
        "published": "Publicado", "updated": "Última comprobación", "by": "Equipo editorial de United for Sitges",
        "sources": "Fuentes", "contents": "En este artículo", "illustration": "Ilustración · United for Sitges",
        "discuss": "Coméntalo en Facebook", "follow": "Sigue a United for Sitges en Facebook", "instagram": "Síguenos en Instagram", "follow_us": "Síguenos en", "back": "← Todos los artículos del Observatorio",
        "correction": "¿Tienes una corrección o una fuente que no hemos tenido en cuenta? Escribe a", "footer": "Información cívica independiente para todas las personas que viven en Sitges. Sin vinculación con el Ayuntamiento ni con ningún partido político.",
        "privacy": "Privacidad"
    }
}
LABELS = {"en": "English", "ca": "Català", "es": "Castellano"}
LOCALES = {"en": "en_GB", "ca": "ca_ES", "es": "es_ES"}


def esc(value):
    return html.escape(str(value), quote=True)


def listing_path(lang):
    return "/observatory/ca/" if lang == "ca" else "/observatory/"


def article_path(article, lang):
    base = "/observatory/es/" if lang == "es" else listing_path(lang)
    return base + article[lang]["slug"] + "/"


def article_langs(article):
    return list(COPY) + [code for code in EXTRA if code in article]


def render_item(item):
    """A paragraph string, or a chart figure whose SVG file is inlined so it uses the page fonts."""
    if isinstance(item, str):
        return f'<p>{esc(item)}</p>'
    svg = (ROOT/item["figure"].lstrip("/")).read_text(encoding="utf-8")
    assert svg.startswith("<svg") and "<script" not in svg
    return f'<figure class="chart">{svg}<figcaption>{esc(item["caption"])}</figcaption></figure>'


def date_label(value, lang):
    parsed = dt.date.fromisoformat(value)
    if lang == "es":
        months = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
        return f"{parsed.day} de {months[parsed.month-1]} de {parsed.year}"
    months = ("January February March April May June July August September October November December".split()
              if lang == "en" else "gener febrer març abril maig juny juliol agost setembre octubre novembre desembre".split())
    return f"{parsed.day} {months[parsed.month-1]} {parsed.year}" if lang == "en" else f"{parsed.day} de {months[parsed.month-1]} de {parsed.year}"


def render_page(lang, title, description, body, paths, image=None, article=None):
    c = COPY.get(lang) or EXTRA[lang]
    alternate = "".join(f'<link rel="alternate" hreflang="{code}" href="{BASE}{path}">' for code, path in paths.items())
    language_links = []
    for code, label in LABELS.items():
        if code not in paths: continue
        current = ' aria-current="page"' if code == lang else ''
        language_links.append(f'<a href="{paths[code]}" lang="{code}" hreflang="{code}"{current}>{label}</a>')
    languages = "".join(language_links)
    structured = ""
    if article:
        data = {"@context":"https://schema.org", "@type":"Article", "headline":title,
                "description":description, "inLanguage":lang, "datePublished":article["published"],
                "dateModified":article["updated"], "author":{"@type":"Organization","name":"United for Sitges"},
                "publisher":{"@type":"Organization","name":"United for Sitges"},
                "mainEntityOfPage":BASE+paths[lang], "image":BASE+image}
        structured = '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace("<","\\u003c")+'</script>'
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | United for Sitges</title><meta name="description" content="{esc(description)}"><meta name="theme-color" content="#1f3864">
<link rel="canonical" href="{BASE}{paths[lang]}">{alternate}<link rel="alternate" hreflang="x-default" href="{BASE}{paths['en']}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:type" content="{'article' if article else 'website'}"><meta property="og:url" content="{BASE}{paths[lang]}">
<meta property="og:image" content="{BASE}{image or '/share-card-bilingual.jpg'}"><meta property="og:image:alt" content="{esc(article[lang]['image_alt'] if article else 'United for Sitges · Units per Sitges')}"><meta property="og:locale" content="{LOCALES[lang]}">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/css/observatory.css">{structured}</head>
<body><a class="skip" href="#content">{c['skip']}</a><header class="masthead"><div class="wrap header-row">
<a class="brand" href="/" aria-label="United for Sitges · Units per Sitges"><img src="/favicon.svg" width="55" height="55" alt=""><span>United for Sitges<br>Units per Sitges</span></a>
<nav class="header-nav" aria-label="{ {'ca':'Navegació principal','es':'Navegación principal'}.get(lang,'Main navigation') }"><a href="/">{c['home']}</a><a href="/community.html">{c['community']}</a><a href="/#elections">{c['elections']}</a><div class="language" aria-label="{'Language' if lang=='en' else 'Idioma'}">{languages}</div></nav></div></header>
<main id="content" class="wrap">{body}</main><footer class="site-footer"><div class="wrap footer-content"><div><p>{c['footer']}</p>{FOOTER_SOCIAL.format(label=c['follow_us'])}</div><a href="/privacy.html">{c['privacy']}</a></div></footer></body></html>'''


def build():
    dataset = json.loads((ROOT/"data/observatory.json").read_text())
    assert dataset["schema_version"] == 1
    all_articles = dataset["articles"]
    ids = [a["id"] for a in all_articles]
    assert len(set(ids)) == len(ids), "Duplicate article ID"
    for a in all_articles:
        assert a["status"] in ("published", "draft")
        for date in (a["published"], a["updated"]): dt.date.fromisoformat(date)
        for lang in article_langs(a):
            assert a[lang]["title"] and a[lang]["sections"]
            assert all(ch in "abcdefghijklmnopqrstuvwxyz0123456789-" for ch in a[lang]["slug"])
        for s in a["sources"]: assert urlparse(s["url"]).scheme == "https"
        assert urlparse(a["facebook_url"]).hostname == "www.facebook.com"
    articles = sorted((a for a in all_articles if a["status"] == "published"), key=lambda a:a["published"], reverse=True)
    outputs = {}
    for lang, c in COPY.items():
        cards = []
        for a in articles:
            t = a[lang]
            href = article_path(a, lang)
            cards.append(f'<article class="story-card"><a href="{href}" tabindex="-1" aria-hidden="true"><img src="{t["image"]}" alt="" width="1254" height="1254" loading="lazy"></a><div class="story-card-content"><span class="tag">{esc(t["category"])}</span><p class="meta"><time datetime="{a["published"]}">{date_label(a["published"],lang)}</time></p><h2><a href="{href}">{esc(t["title"])}</a></h2><p>{esc(t["summary"])}</p><a href="{href}">{c["read"]}</a></div></article>')
        paths = {code:listing_path(code) for code in COPY}
        body = f'<section class="hero"><p class="eyebrow">United for Sitges · Units per Sitges</p><h1>{c["name"]}</h1><p class="intro">{c["intro"]}</p><p>{c["description"]}</p><p class="editorial-note">{c["note"]}</p></section><div class="article-list">{"".join(cards) or esc(c["no_posts"])}</div><section class="method"><h2>{c["method"]}</h2><p>{c["method_text"]}</p><p class="corrections">{c["correction"]} <a href="mailto:hello@unitedforsitges.com">hello@unitedforsitges.com</a>.</p></section>'
        outputs[paths[lang]+"index.html"] = render_page(lang,c["name"],c["description"],body,paths)
    for lang in list(COPY) + list(EXTRA):
        c = COPY.get(lang) or EXTRA[lang]
        for a in articles:
            if lang not in a: continue
            t=a[lang]; paths={code:article_path(a,code) for code in article_langs(a)}
            sections=[]; links=[]
            for n,s in enumerate(t["sections"],1):
                anchor=f"section-{n}"
                paragraphs="".join(render_item(x) for x in s.get("paragraphs",[]))
                bullets='<ul>'+''.join(f'<li>{esc(x)}</li>' for x in s["bullets"] )+'</ul>' if s.get("bullets") else ''
                sections.append(f'<section id="{anchor}"><p class="label">{esc(s["label"])}</p><h2>{esc(s["title"])}</h2>{paragraphs}{bullets}</section>')
                links.append(f'<a href="#{anchor}">{esc(s.get("nav", s["label"]))}</a>')
            sources=''.join(f'<li><a href="{esc(s["url"])}" rel="noopener">{esc(s["title"])}</a><span class="source-date">{esc(s["publisher"])} · <time datetime="{s["date"]}">{date_label(s["date"],lang)}</time></span></li>' for s in a["sources"])
            facebook_label = c['discuss'] if '/permalink.php?' in a['facebook_url'] else c['follow']
            body=f'''<div class="article-top"><div><p class="breadcrumbs"><a href="{listing_path('ca' if lang=='ca' else 'en')}">{c['name']}</a> / {esc(t['category'])}</p><span class="tag">{esc(t['category'])}</span><h1>{esc(t['title'])}</h1><p class="intro">{esc(t['summary'])}</p><p class="meta">{esc(t.get('byline', c['by']))}<br>{c['published']}: <time datetime="{a['published']}">{date_label(a['published'],lang)}</time> · {c['updated']}: <time datetime="{a['updated']}">{date_label(a['updated'],lang)}</time></p></div><figure><img class="article-image" src="{t['image']}" alt="{esc(t['image_alt'])}" width="1254" height="1254"><figcaption>{c['illustration']}</figcaption></figure></div>
<div class="article-layout"><article class="article-body">{''.join(sections)}<p><a class="button" href="{esc(a['facebook_url'])}">{facebook_label}</a> <a class="button" href="{INSTAGRAM_URL}">{c['instagram']}</a></p><section class="sources" id="sources"><h2>{c['sources']}</h2><ol>{sources}</ol></section><p class="corrections">{c['correction']} <a href="mailto:hello@unitedforsitges.com">hello@unitedforsitges.com</a>.</p><p><a class="back" href="{listing_path('ca' if lang=='ca' else 'en')}">{c['back']}</a></p></article><nav class="reading-nav" aria-label="{c['contents']}"><strong>{c['contents']}</strong>{''.join(links)}<a href="#sources">{c['sources']}</a></nav></div>'''
            outputs[paths[lang]+"index.html"]=render_page(lang,t["title"],t["summary"],body,paths,t["image"],a)
    for path, content in outputs.items():
        dest=ROOT/path.lstrip('/')
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(content,encoding="utf-8")
    print(f"Built {len(outputs)} pages from {len(articles)} published article(s).")


if __name__ == "__main__":
    build()
