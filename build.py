# -*- coding: utf-8 -*-
"""Builds the website into the docs/ folder.   Run:  python build.py"""
import json
from html import escape
from pathlib import Path

import content as c

OUT = Path(__file__).parent / "docs"
PAGES = ["index", "publications", "teaching", "talks", "videos"]
SCRIPTS = {"publications": "filter.js", "videos": "videos.js"}

UI = {
    "home": ("الرئيسية", "Home"),
    "publications": ("المنشورات", "Publications"),
    "teaching": ("التدريس", "Teaching"),
    "talks": ("المحاضرات والتحكيم", "Talks and service"),
    "talks_nav": ("المحاضرات", "Talks"),
    "videos": ("المرئيات", "Videos"),
    "play": ("تشغيل", "Play"),
    "contact": ("التواصل", "Contact"),
    "skip": ("انتقل إلى المحتوى", "Skip to content"),
    "menu": ("أقسام الموقع", "Site sections"),
    "write": ("راسله بالبريد", "Send an email"),
    "about": ("نبذة", "About"),
    "ijazas": ("الإجازات", "Traditional licences (ijāzāt)"),
    "languages": ("اللغات", "Languages"),
    "areas": ("مجالات البحث", "Research areas"),
    "featured": ("كتب مختارة", "Selected books"),
    "allpubs": ("كل المنشورات", "All publications"),
    "degrees": ("التكوين العلمي", "Education"),
    "books": ("الكتب المنشورة", "Published books"),
    "papers": ("الدراسات والأبحاث المحكمة", "Refereed studies and papers"),
    "forthcoming": ("كتب تحت الطبع", "Books in press"),
    "editions": ("نصوص قيد التحقيق والإعداد للنشر", "Critical editions in preparation"),
    "textbooks": ("مقررات مدرسية", "School textbooks"),
    "read": ("قراءة النص الكامل", "Read the full text"),
    "aboutbook": ("تعريف بالكتاب", "Read about this book"),
    "filter": ("تصفية حسب المجال", "Filter by area"),
    "all": ("الكل", "All"),
    "posts": ("المسار المهني", "Career"),
    "courses": ("المقررات التي درّسها", "Courses taught"),
    "visiting": ("أستاذ زائر", "Visiting positions"),
    "curriculum": ("تطوير البرامج والمناهج", "Curriculum development"),
    "supervision": ("الإشراف العلمي", "Supervision"),
    "talklist": ("محاضرات ومؤتمرات مختارة", "Selected talks and conferences"),
    "workshops": ("دورات علمية مختارة", "Selected courses and workshops"),
    "review": ("التحكيم العلمي", "Peer review"),
    "memberships": ("العضويات العلمية", "Memberships"),
    "email": ("البريد الإلكتروني", "Email"),
    "publead": (
        "كتب وأبحاث محكمة وتحقيقات، من سنة 2002 إلى 2022.",
        "Books, refereed papers and critical editions, from 2002 to 2022.",
    ),
    "teachlead": (
        "أكثر من ثلاثين سنة في التعليم، من المدرسة الابتدائية إلى سلك الدكتوراه.",
        "More than thirty years of teaching, from primary school to doctoral level.",
    ),
    "talkslead": (
        "محاضرات في جامعات ومراكز علمية بالعالم العربي وأوربا وأمريكا الشمالية، وتحكيم لمجلات وهيئات علمية.",
        "Lectures at universities and centres in the Arab world, Europe and North America, and review work for journals and institutions.",
    ),
}


class Site:
    def __init__(self, i):
        self.i = i
        self.lang = ("ar", "en")[i]
        self.root = ("", "../")[i]

    def t(self, pair):
        # plain quotation marks: many web fonts lack the ayn and hamza signs
        return escape(pair[self.i].replace("ʿ", "‘").replace("ʾ", "’"), quote=False)

    def ui(self, key):
        return self.t(UI[key])

    # -------------------------------------------------------- list rows
    def title(self, pair, tag="h3"):
        """A translated title is followed by the title in its original language."""
        out = f"<{tag}>{self.t(pair)}</{tag}>"
        if pair[0] in c.ENGLISH_ORIGINALS:
            if not self.i:
                out += f'<p class="orig"><span lang="en" dir="ltr">{escape(pair[1], quote=False)}</span></p>'
        elif self.i:
            out += f'<p class="orig"><span lang="ar" dir="rtl">{escape(pair[0], quote=False)}</span></p>'
        return out

    def works(self, items, dated=True):
        rows = []
        for year, area, title, meta in items:
            y = f'<span class="year">{year}</span>' if dated else ""
            label = self.t(c.AREAS[area][0])
            url = c.LINKS.get(title[0]) or c.ABOUT_LINKS.get(title[0])
            text = self.ui("read" if title[0] in c.LINKS else "aboutbook")
            read = (
                f'<a class="read" href="{escape(url)}" aria-label="{text}: {escape(self.t(title))}">{text}</a>'
                if url else ""
            )
            first = "" if rows else ' class="first"'
            rows.append(
                f'<li data-area="{area}"{first}>{y}<div>{self.title(title)}'
                f'<p class="meta">{self.t(meta)}</p>{read}</div>'
                f'<span class="dot {area}" title="{label}"><span class="vh">{label}</span></span></li>'
            )
        return f'<ol class="rows works{"" if dated else " undated"}">{"".join(rows)}</ol>'

    def dated(self, items, orig=False):
        rows = []
        for when, title, meta in items:
            when = when if isinstance(when, str) else when[self.i]
            head = self.title(title) if orig else f"<h3>{self.t(title)}</h3>"
            rows.append(
                f'<li><span class="year">{when}</span><div>{head}<p class="meta">{self.t(meta)}</p></div></li>'
            )
        return f'<ol class="rows">{"".join(rows)}</ol>'

    def bullets(self, items, cls="plain"):
        return f'<ul class="{cls}">' + "".join(f"<li>{self.t(x)}</li>" for x in items) + "</ul>"

    def section(self, key, body, cls=""):
        return f'<section class="band split {cls}" id="{key}"><h2>{self.ui(key)}</h2><div>{body}</div></section>'

    # -------------------------------------------------------- pages
    def index(self):
        r = self.root
        hero = f"""
<section class="hero">
  <div class="hero-text">
    <h1>{self.t(c.NAME)}</h1>
    <p class="role">{self.t(c.ROLE)}</p>
    <p class="lede">{self.t(c.LEDE)}</p>
    <p class="actions"><a class="button" href="publications.html">{self.ui('publications')}</a>
    <a class="button quiet" href="mailto:{c.EMAIL}">{self.ui('write')}</a></p>
  </div>
  <picture>
    <source media="(max-width:600px)" srcset="{r}assets/studio-close.jpg">
    <img src="{r}assets/studio.jpg" srcset="{r}assets/studio-900.jpg 900w, {r}assets/studio.jpg 1562w" sizes="(max-width:1140px) 100vw, 66vw"
      width="1562" height="785" alt="{self.t(c.STUDIO_ALT)}" fetchpriority="high">
  </picture>
</section>"""
        about = f"""
<section class="band about" id="about">
  <div class="matn"><h2>{self.ui('about')}</h2>{''.join(f'<p>{self.t(p)}</p>' for p in c.BIO)}</div>
  <aside class="hashiya">
    <h3>{self.ui('ijazas')}</h3>{self.bullets(c.IJAZAS)}
    <h3>{self.ui('languages')}</h3><p>{self.t(c.LANGUAGES)}</p>
  </aside>
  <img class="portrait" src="{r}assets/portrait.jpg" srcset="{r}assets/portrait-560.jpg 560w, {r}assets/portrait.jpg 1000w"
    sizes="(max-width:860px) 80vw, 34vw" width="1000" height="969" loading="lazy" alt="{self.t(c.PORTRAIT_ALT)}">
</section>"""
        areas = "".join(
            f'<li><a href="publications.html?area={k}"><span class="dot {k}"></span>'
            f"<h3>{self.t(n)}</h3><p>{self.t(d)}</p></a></li>"
            for k, (n, d) in c.AREAS.items() if d[0]
        )
        areas = f'<section class="band areas" id="areas"><h2>{self.ui("areas")}</h2><ul>{areas}</ul></section>'
        books = {b[2][0]: b for b in c.BOOKS}
        feat = "".join(
            f'<li><span class="year">{books[k][0]}</span>{self.title(books[k][2])}<p>{self.t(txt)}</p></li>'
            for k, txt in c.FEATURED
        )
        feat = (
            f'<section class="band featured" id="featured"><h2>{self.ui("featured")}</h2><ul>{feat}</ul>'
            f'<p><a class="more" href="publications.html">{self.ui("allpubs")}</a></p></section>'
        )
        return hero + about + areas + feat + self.section("degrees", self.dated(c.DEGREES), "ruled")

    def head(self, key, lead, pic=""):
        img = f'<img src="{self.root}assets/book.jpg" width="458" height="256" alt="">' if pic else ""
        return f'<section class="band pagehead"><div><h1>{self.ui(key)}</h1><p class="lede">{self.ui(lead)}</p></div>{img}</section>'

    def publications(self):
        chips = f'<button type="button" data-f="" aria-pressed="true">{self.ui("all")}</button>' + "".join(
            f'<button type="button" data-f="{k}" aria-pressed="false"><span class="dot {k}"></span>{self.t(v[0])}</button>'
            for k, v in c.AREAS.items()
        )
        return (
            self.head("publications", "publead", True)
            + f'<div class="band filter" role="group" aria-label="{self.ui("filter")}" hidden>{chips}</div>'
            + self.section("books", self.works(c.BOOKS))
            + self.section("papers", self.works(c.PAPERS), "ruled")
            + self.section("forthcoming", self.works(c.FORTHCOMING, False), "ruled")
            + self.section("editions", self.works(c.EDITIONS, False), "ruled")
            + self.section("textbooks", f'<p class="prose">{self.t(c.TEXTBOOKS)}</p>', "ruled")
        )

    def teaching(self):
        cur = "".join(f"<li><h3>{self.t(a)}</h3><p>{self.t(b)}</p></li>" for a, b in c.CURRICULUM)
        return (
            self.head("teaching", "teachlead")
            + self.section("posts", self.dated(c.POSTS))
            + self.section("courses", self.bullets(c.COURSES, "columns"), "cobalt")
            + self.section("visiting", self.dated(c.VISITING))
            + self.section("curriculum", f'<ul class="pairs">{cur}</ul>', "ruled")
            + self.section("supervision", f'<p class="prose">{self.t(c.SUPERVISION)}</p>', "ruled")
        )

    def talks(self):
        return (
            self.head("talks", "talkslead")
            + self.section("talklist", self.dated(c.TALKS, True))
            + self.section("workshops", self.dated(c.WORKSHOPS), "ruled")
            + self.section("review", self.bullets(c.REVIEW, "columns"), "cobalt")
            + self.section("memberships", self.bullets(c.MEMBERSHIPS, "columns"))
        )

    def videos(self):
        out = f'<section class="band pagehead"><div><h1>{self.ui("videos")}</h1><p class="lede">{self.t(c.VIDEOS_LEDE)}</p></div></section>'
        for s in c.VIDEO_SERIES:
            # a series without summaries is shown as smaller cards
            small = "" if any(e[4] for e in s["episodes"]) else " small"
            cards = ""
            for n, (vid, length, date, title, text) in enumerate(s["episodes"], 1):
                number = f'<span class="number">{n}</span>' if s.get("numbered", True) else ""
                cards += (
                    f'<li><a class="video" href="https://www.youtube.com/watch?v={vid}" data-id="{vid}" '
                    f'aria-label="{self.ui("play")}: {self.t(title)}">'
                    f'<img src="https://i.ytimg.com/vi/{vid}/{s["thumbnail"]}.jpg" width="640" height="360" loading="lazy" alt="">'
                    f'<span class="length" dir="ltr">{length}</span></a>'
                    f'<div class="episode">{number}<div>{self.title(title)}'
                    + (f"<p>{self.t(text)}</p>" if text else "")
                    + (f'<p class="meta">{self.t(date)}</p>' if date else "")
                    + "</div></div></li>"
                )
            more = f'<p><a class="more" href="{s["link"][0]}">{self.t(s["link"][1])}</a></p>' if s["link"] else ""
            out += (
                f'<section class="band series"><h2>{self.t(s["name"])}</h2><p class="prose">{self.t(s["intro"])}</p>'
                f'<ol class="episodes{small}">{cards}</ol>{more}</section>'
            )
        return out

    # -------------------------------------------------------- shell
    def page(self, name):
        i, r = self.i, self.root
        body = getattr(self, name)()
        label = "home" if name == "index" else name
        title = c.NAME[i] if name == "index" else f"{UI[name][i]} | {c.NAME[i]}"
        leads = {"index": c.LEDE, "publications": UI["publead"], "teaching": UI["teachlead"], "talks": UI["talkslead"], "videos": c.VIDEOS_LEDE}
        desc = leads[name][i]
        nav = "".join(
            f'<a href="{p}.html"{" aria-current=page" if p == name else ""}>{self.ui({"index": "home", "talks": "talks_nav"}.get(p, p))}</a>'
            for p in PAGES
        )
        other = f"en/{name}.html" if i == 0 else f"../{name}.html"
        switch = f'<a class="lang" href="{other}" lang="{("en", "ar")[i]}">{("English", "العربية")[i]}</a>'
        fonts = "family=Noto+Naskh+Arabic:wght@400;500;700&family=" + (
            "Reem+Kufi:wght@400;500;600" if i == 0
            else "Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Alegreya+Sans:wght@400;500;700"
        )
        seo = ""
        if c.SITE_URL:
            base = c.SITE_URL.rstrip("/") + "/"
            f = "" if name == "index" else f"{name}.html"
            here = base + ("en/" if i else "") + f
            seo = (
                f'<link rel="canonical" href="{here}"><link rel="alternate" hreflang="ar" href="{base}{f}">'
                f'<link rel="alternate" hreflang="en" href="{base}en/{f}">'
                f'<meta property="og:url" content="{here}"><meta property="og:image" content="{base}assets/studio.jpg">'
            )
        person = ""
        if name == "index":
            person = '<script type="application/ld+json">' + json.dumps({
                "@context": "https://schema.org", "@type": "Person", "name": c.NAME[1], "alternateName": c.NAME[0],
                "jobTitle": c.ROLE[i], "affiliation": {"@type": "CollegeOrUniversity", "name": "Qatar University"},
                "sameAs": [f"https://orcid.org/{c.ORCID}"],
            }, ensure_ascii=False) + "</script>"
        return f"""<!DOCTYPE html>
<html lang="{self.lang}" dir="{('rtl', 'ltr')[i]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:type" content="website">
{seo}<link rel="icon" href="{r}assets/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<link rel="stylesheet" href="{r}assets/style.css">
{person}</head>
<body class="{name}">
<a class="skip" href="#main">{self.ui('skip')}</a>
<header><a class="brand" href="index.html">{self.t(c.NAME)}</a><nav aria-label="{self.ui('menu')}">{nav}</nav>{switch}</header>
<main id="main">{body}</main>
<footer class="band" id="contact"><h2>{self.ui('contact')}</h2>
<div><a class="mail" href="mailto:{c.EMAIL}" dir="ltr">{c.EMAIL}</a>
<p>{self.t(c.ROLE)}</p>
<p><a href="https://orcid.org/{c.ORCID}">ORCID <bdi>{c.ORCID}</bdi></a></p></div></footer>
{f'<script src="{r}assets/{SCRIPTS[name]}"></script>' if name in SCRIPTS else ''}</body>
</html>
"""


def main():
    known = {w[2][0] for w in c.BOOKS + c.PAPERS + c.FORTHCOMING + c.EDITIONS}
    for title in [*c.LINKS, *c.ABOUT_LINKS, *c.ENGLISH_ORIGINALS]:
        if title not in known:
            raise SystemExit(f"No publication has this exact title: {title}")
    for i in (0, 1):
        site = Site(i)
        folder = OUT / ("en" if i else "")
        folder.mkdir(parents=True, exist_ok=True)
        for name in PAGES:
            (folder / f"{name}.html").write_text(site.page(name), encoding="utf-8", newline="\n")
    (OUT / ".nojekyll").write_text("")
    if c.SITE_URL:
        base = c.SITE_URL.rstrip("/") + "/"
        # GitHub Pages reads its custom domain from this file
        (OUT / "CNAME").write_text(base.split("/")[2] + "\n", encoding="utf-8", newline="\n")
        urls = [base + p + ("" if n == "index" else f"{n}.html") for p in ("", "en/") for n in PAGES]
        (OUT / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n", encoding="utf-8")
    print(f"Built {len(PAGES) * 2} pages in {OUT}")


if __name__ == "__main__":
    main()
