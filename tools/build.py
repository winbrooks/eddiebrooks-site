#!/usr/bin/env python3
"""Generates the static pages (shared header/footer). Run from the repo root: python3 tools/build.py
Output is plain HTML; this script is only a convenience for keeping header/footer identical."""
import html, os, shutil

SITE = "https://www.eddiebrooks.org"
SITE_TITLE = "Eddie Brooks - Author / Musician"
TODAY = "2026-12-01"
COPY = "COPYRIGHT ©2010 - 2026 EDWIN BROOKS. ALL RIGHTS RESERVED."
OG_LOGO = SITE + "/assets/img/logo-header.png"
e = html.escape
AMZ = lambda asin: "https://www.amazon.com/dp/" + asin

NAV = [("All Not Fit To Breed", ""), ("Other Titles", "other-titles/"), ("Music", "music/"), ("Guest Vocals", "guest-vocals/")]

VIDEOS = [  # order = gallery order (newest first)
    dict(slug="hosted-with-custom-z9ehj-dk54m-kn9sj-97mwl", title="The Testimony", yt="ijRE_0XFXQQ", thumb="the-testimony.jpg"),
    dict(slug="planet-earth-mejnx-gxhec-h2w7n-asbtx", title="Heaven – Sidewalk Mule", yt="dqJOnAyYId0", thumb="heaven-sidewalk-mule.jpg"),
    dict(slug="everything-to-sell-anything-427ge-t8t94-ys9pb-66ldh", title="You know, sometimes words have no meaning.", yt="zOK-nmF8mkA", thumb="words-have-no-meaning.jpg"),
    dict(slug="john-mcenroe-does-voice-over-now-zpk5h-8j8df-l4lyz-5msjf", title="Easter is Special", yt="fxlbxDmVink", thumb=None),
    dict(slug="how-to-create-an-under-construction-page-nmhkn-c6mkn-ynts7-r9p5l", title="Renew Me, O Eternal Light", yt="grN-beOxylI", thumb="renew-me-o-eternal-light.jpg"),
]

def header(rel, active, solid=False, absolute=False):
    p = "/" if absolute else rel
    items = []
    for label, href in NAV:
        cur = ' aria-current="page"' if label == active else ""
        items.append(f'<li><a href="{p}{href}"{cur}>{e(label)}</a></li>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header{' solid' if solid else ''}">
  <a class="logo" href="{p or './'}"><img src="{p}assets/img/logo-header.png" width="1500" height="157" alt="Eddie Brooks, author &amp; musician"></a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
  <nav class="site-nav" id="site-nav" aria-label="Main">
    <ul>
      {chr(10).join("      " + i for i in items).strip()}
    </ul>
  </nav>
</header>'''

def footer():
    return f'''<hr class="footer-rule">
<footer class="site-footer"><p>{COPY}</p></footer>'''

def page(*, rel, path, title, desc, body, active="", light=False, solid=False, og_image=OG_LOGO, og_w=1500, og_h=157, absolute=False, noindex=False, full_title=None):
    p = "/" if absolute else rel
    url = SITE + "/" + path
    t = full_title or (title + " — " + SITE_TITLE if title else SITE_TITLE)
    robots = '\n<meta name="robots" content="noindex">' if noindex else ""
    canon = "" if noindex else f'\n<link rel="canonical" href="{url}">'
    og = f'''
<meta property="og:site_name" content="{e(SITE_TITLE)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="{og_w}">
<meta property="og:image:height" content="{og_h}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{e(t)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{og_image}">''' if not noindex else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">{robots}{canon}{og}
<link rel="icon" href="{p}assets/img/favicon.ico" sizes="48x48">
<link rel="icon" href="{p}assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png">
<meta name="theme-color" content="#757263">
<link rel="preload" href="{p}assets/fonts/anton-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}css/site.css">
</head>
<body{' class="light"' if light else ''}>
{header(rel, active, solid, absolute)}
<main id="main">
{body}
</main>
{footer()}
<script src="{p}js/site.js" defer></script>
</body>
</html>
'''

def write(path, content):
    d = os.path.dirname(path)
    if d: os.makedirs(d, exist_ok=True)
    open(path, "w", encoding="utf-8").write(content)

def ext(href, text, cls="btn"):
    return f'<a class="{cls}" href="{href}" target="_blank" rel="noopener noreferrer">{text}</a>'

# ---------- Home ----------
home_body = f'''<section class="hero art">
  <div class="hero-grid">
    <picture><source srcset="assets/img/cover-all-not-fit-to-breed.webp" type="image/webp"><img src="assets/img/cover-all-not-fit-to-breed.png" width="1000" height="1365" alt="Cover of All Not Fit To Breed by Eddie Brooks"></picture>
    <div class="hero-text">
      <h1>All Not Fit To Breed</h1>
      <p class="byline">by Eddie Brooks</p>
      <p>“But you also had people that were, very fine people, on both sides.”</p>
      <p>So we were told after the Charlottesville protests in 2017. A woman voicing her opinion on one side was victimized and killed by a white supremacist from the other side.</p>
      <p>Ninety years ago a small group of doctors, lawyers and judges sided against a young woman who had been raped. They were white supremacists of a different sort. In the Supreme Court’s opinion, she was an “imbecile.” She was sterilized against her will. Tens of thousands of forced sterilizations followed.</p>
      <p>Very fine people are capable of extraordinary evil.</p>
      <p>Carrie Buck lived in Charlottesville. Her story is illuminated by Helen McReynolds, her friend, a fictional counterpart. It is a story of eugenics in the American South in the 1920s. It is the story of two lives defined and altered by chauvinism and bigotry. Helen tells Carrie’s story by telling her own.</p>
      {ext(AMZ("B09G9RVV7J"), "READ THE BOOK")}
    </div>
  </div>
</section>
<section class="reviews" aria-label="Reader reviews">
  <div class="reviews-grid">
    <div class="col">
    <blockquote>“All Not Fit To Breed is easy to get into and hard to put down.”</blockquote>
    <blockquote>“The vivid portrayal of each character makes it difficult to discern where fact ends and fiction begins. If you are a lover of historical fiction like I am, this moving and meaningful story is a great read.”</blockquote>
    </div>
    <div class="col">
    <blockquote>“Even though the subject matter portrayed one of the darker sides of US history. I highly recommend it.”</blockquote>
    <blockquote>“Eddie’s talent for historical fiction on full display. An enthralling structure sustained by fascinating characters and period detail.”</blockquote>
    </div>
  </div>
</section>
<section class="bio art">
  <div class="bio-grid">
    <div>
      <h2>Eddie Brooks</h2>
      <p>Eddie Brooks is a novelist and musician. He has lived south of the Mason Dixon Line all of his life. Through the years he has worked as a forklift operator, hospital delivery driver, teacher, choir director, solo performer, busker, musician and writer. He and his wife Alison live in Mount Airy, Maryland. They have two cats and a son.</p>
    </div>
    <img class="bio-photo" src="assets/img/eddie-busking.jpg" width="750" height="750" alt="Black-and-white photo of Eddie Brooks busking with a guitar in front of a brick wall">
  </div>
</section>
<section class="more">
  <h2>Other Titles</h2>
  <h3>The Sam Fosdick Trilogy</h3>
  <div class="covers">
    <a href="{AMZ("B09X6LHNL8")}" target="_blank" rel="noopener noreferrer"><img src="assets/img/cover-fentress-corner.jpg" width="1000" height="1591" loading="lazy" alt="Cover of Fentress Corner, book one of the Sam Fosdick Trilogy"></a>
    <a href="{AMZ("B09X4Z4TTJ")}" target="_blank" rel="noopener noreferrer"><img src="assets/img/cover-double-knots.jpg" width="1000" height="1591" loading="lazy" alt="Cover of Double Knots, book two of the Sam Fosdick Trilogy"></a>
    <a href="{AMZ("B09X6L47MH")}" target="_blank" rel="noopener noreferrer"><img src="assets/img/cover-mean-streak.jpg" width="1000" height="1591" loading="lazy" alt="Cover of Mean Streak, book three of the Sam Fosdick Trilogy"></a>
  </div>
  <a class="btn" href="other-titles/">EXPLORE THE TRILOGY</a>
  <div class="covers two">
    <a href="{AMZ("B0B5YZM7KW")}" target="_blank" rel="noopener noreferrer"><img src="assets/img/cover-handstands.jpg" width="1000" height="1360" loading="lazy" alt="Cover of Handstands: Fifteen Summer Stories by Eddie Brooks"></a>
    <a href="{AMZ("B0C2RH7JZ9")}" target="_blank" rel="noopener noreferrer"><img src="assets/img/cover-nags-head-1958.jpg" width="1000" height="1509" loading="lazy" alt="Cover of Nags Head, 1958 by Eddie Brooks"></a>
  </div>
</section>'''
write("index.html", page(rel="", path="", title="", desc="Eddie Brooks is a novelist and musician. Read All Not Fit To Breed, a historical novel about Carrie Buck and eugenics in the American South in the 1920s.", body=home_body, active="All Not Fit To Breed"))

# ---------- Other titles ----------
def book(img, w, h, name, blurb, asin, alt):
    return f'''    <article class="book">
      <a href="{AMZ(asin)}" target="_blank" rel="noopener noreferrer"><img src="../assets/img/{img}" width="{w}" height="{h}" loading="lazy" alt="{e(alt)}"></a>
      <h2>{name}</h2>
      <p>{blurb}</p>
      {ext(AMZ(asin), "READ NOW", "btn small")}
    </article>'''
ot_body = f'''<section class="page-hero art">
  <div class="narrow">
    <h1>The Sam Fosdick Trilogy</h1>
    <p>Katie Fosdick died when her brother Sam was ten. His life was rocked to its foundation; she sees his every move. At fifteen, a summer romance nearly does him in, but a ninth-grade bad-ass saves him from himself. At seventeen, a college sophomore splits his world in half. At twenty, he’s a self-destructive rock musician standing at the crossroads, trying to flag a ride.</p>
  </div>
</section>
<section class="books">
  <div class="books-grid">
{book("cover-fentress-corner.jpg",1000,1591,"Fentress Corner","In Fentress Corner, the first book in the Sam Fosdick Trilogy, the year is 1968, the bloodiest year of the Vietnam War. Political assassinations and racial strife rock the country, but Sam is an average kid who lives and works in a beach town—not life and death stuff. Or is it?","B09X6LHNL8","Cover of Fentress Corner, book one of the Sam Fosdick Trilogy")}
{book("cover-double-knots.jpg",1000,1591,"Double Knots","Double Knots is the second book in this series. It’s 1970: two girlfriends, a guitar-playing guru, a sinister river, his grandfather's shoes. Who can make sense of all that? Sam copes with seventeen years of life turned inside out. Her name is April.","B09X4Z4TTJ","Cover of Double Knots, book two of the Sam Fosdick Trilogy")}
{book("cover-mean-streak.jpg",1000,1591,"Mean Streak","In Mean Streak, third in the series, it's 1973. After flunking out of college, music is the only thing left. Sam’s band is booked out-of-town for a two-day tour. When they return ten days later, everything has changed. Everything.","B09X6L47MH","Cover of Mean Streak, book three of the Sam Fosdick Trilogy")}
  </div>
</section>'''
write("other-titles/index.html", page(rel="../", path="other-titles/", title="Other Titles", desc="The Sam Fosdick Trilogy by Eddie Brooks: Fentress Corner, Double Knots and Mean Streak, three novels following one boy from 1968 to 1973.", body=ot_body, active="Other Titles"))

# ---------- Music ----------
music_body = '''<section class="music art">
  <div class="music-wrap">
    <div class="music-intro">
      <h1>Eddie Brooks</h1>
      <p>Eddie Brooks has been a journeyman musician most of his life. He got a late start. At twenty, the harmonica substituted for college. Guitar and saxophone followed. He performed as a professional singer/guitarist for three decades, bars, colleges, street corners, places with busted out windows and the Kennedy Center, but mostly bars. He taught music; he was a church musician for sixteen years. There were two bands, The Del Marvas, a surf band, and Sidewalk Mule, an Americana/bluegrass outfit. Both were short-lived. There was a country duo and several street brass bands in need of a tuba player. There are recordings as you can see.</p>
    </div>
    <div class="music-row">
      <div class="photo"><img src="../assets/img/music-contact-sheet.jpg" width="1200" height="1699" loading="lazy" alt="Black-and-white contact sheet of six head-and-shoulders portraits of a man, each with a black bar across the eyes"></div>
      <div class="copy">
        <h2>Guest Vocals Project</h2>
        <p>The GuestVocals channel combines snippets of mass produced speech with sonic absurdities built within the tenets of Dadaism, an artistic movement born in Zürich, Switzerland in the early 20th century. Here, the assembler’s task combines political protest, chance, and meticulously constructed musical nonsense: banjos, factory noise, words of wisdom, a tuna can striking a linoleum floor, all recorded using expensive microphones. Images melded to sound were compiled as quickly as possible. In other words, GuestVocals are readymade sounds of modern life.</p>
        <p>Enjoy. Or not.</p>
        <p><a href="https://www.youtube.com/@GuestVocals24" target="_blank" rel="noopener noreferrer">Explore the project here.</a></p>
      </div>
    </div>
    <div class="music-row flip">
      <div class="copy">
        <h2>Sidewalk Mule</h2>
        <p>Sidewalk Mule was a short-lived Americana and bluegrass band. The band folded, yet the work continues as a studio fabrication covering those musical genres and others. The goal, obscurity, has long since been achieved; in some ways, it has been surpassed. Some of the songs on this channel reflect the bread and butter years of the band. The rock songs were a byproduct of the book “Mean Streak” found on the literary portion of this website. A few songs showcase the spoken word and/or industrial sounds as found on Eddie Brooks’ Dadaist channel, GuestVocals.</p>
        <p><a href="https://www.youtube.com/user/SidewalkMule" target="_blank" rel="noopener noreferrer">Explore the project here.</a></p>
      </div>
      <div class="photo"><img src="../assets/img/music-painting.jpg" width="1166" height="1457" loading="lazy" alt="Detail of a painting: a woman in blue, a woman in red holding a scarf and a man in overalls sit on a giant cornucopia of harvest produce"></div>
    </div>
    <div class="embed">
      <iframe title="Eddie Brooks on SoundCloud" loading="lazy" scrolling="no" allow="autoplay" src="https://w.soundcloud.com/player/?visual=true&amp;url=https%3A%2F%2Fapi.soundcloud.com%2Fusers%2F1140691912&amp;show_artwork=true"></iframe>
    </div>
  </div>
</section>'''
write("music/index.html", page(rel="../", path="music/", title="Music", desc="Eddie Brooks, journeyman musician: the Dadaist GuestVocals project, the band Sidewalk Mule, and recordings on SoundCloud and YouTube.", body=music_body, active="Music"))

# ---------- Guest Vocals gallery ----------
def thumb(v, rel, alt=True):
    if v["thumb"]:
        return f'<span class="thumb"><img src="{rel}assets/img/video-thumbs/{v["thumb"]}" width="1280" height="720" loading="lazy" alt="Video thumbnail: {e(v["title"])}"></span>'
    return '<span class="thumb na">Video no longer available on YouTube</span>'
tiles = "\n".join(f'''    <li class="tile"><a href="v/{v["slug"]}/">{thumb(v, "../")}<h2>{e(v["title"])}</h2></a></li>''' for v in VIDEOS)
gv_body = f'''<div class="gallery-main">
  <h1 class="sr-only">Guest Vocals</h1>
  <ul class="gallery">
{tiles}
  </ul>
</div>'''
write("guest-vocals/index.html", page(rel="../", path="guest-vocals/", title="Guest Vocals", desc="GuestVocals: experimental films and music by Eddie Brooks, built from snippets of found speech and sonic absurdity.", body=gv_body, active="Guest Vocals", light=True, solid=True))

# ---------- Video pages ----------
for i, v in enumerate(VIDEOS):
    rel = "../../../"
    if v["thumb"]:
        player = f'''<div class="player"><button class="play" type="button" data-yt="{v["yt"]}" data-title="{e(v["title"])}" aria-label="Play video: {e(v["title"])}"><img src="{rel}assets/img/video-thumbs/{v["thumb"]}" width="1280" height="720" alt="Video thumbnail: {e(v["title"])}"><span class="play-icon" aria-hidden="true"></span></button></div>
<p class="watch"><a href="https://www.youtube.com/watch?v={v["yt"]}" target="_blank" rel="noopener noreferrer">Watch on YouTube</a></p>'''
    else:
        player = f'''<div class="player"><p class="na">This video is no longer available on YouTube.</p></div>'''
    nxt = ""
    if i + 1 < len(VIDEOS):
        n = VIDEOS[i + 1]
        nxt = f'<div class="next"><a href="../{n["slug"]}/"><small>Next</small><span class="t">{e(n["title"])}</span></a></div>'
    others = "\n".join(f'      <li><a href="../{o["slug"]}/">{thumb(o, rel)}<span class="label">{e(o["title"])}</span></a></li>' for o in VIDEOS if o is not v)
    body = f'''<div class="video-top">
{player}
</div>
<div class="video-body"><h1>{e(v["title"])}</h1></div>
{nxt}
<section class="related">
  <h2>You might also like</h2>
  <ul>
{others}
  </ul>
</section>'''
    og_img = SITE + "/assets/img/video-thumbs/" + v["thumb"] if v["thumb"] else OG_LOGO
    write(f'guest-vocals/v/{v["slug"]}/index.html', page(rel=rel, path=f'guest-vocals/v/{v["slug"]}/', title=v["title"], desc=f'{v["title"]} — a GuestVocals video by Eddie Brooks.', body=body, active="Guest Vocals", light=True, solid=True, og_image=og_img, og_w=1280 if v["thumb"] else 1500, og_h=720 if v["thumb"] else 157))

# ---------- 404 ----------
nf = '''<section class="nf">
  <h1>Page not found</h1>
  <p>Sorry, that page doesn’t exist. Try the menu above, or <a href="/">go to the home page</a>.</p>
</section>'''
write("404.html", page(rel="/", path="404.html", title="Page not found", desc="Page not found.", body=nf, absolute=True, noindex=True))

# ---------- robots / sitemap ----------
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
urls = [""] + ["other-titles/", "music/", "guest-vocals/"] + [f'guest-vocals/v/{v["slug"]}/' for v in VIDEOS]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"  <url><loc>{SITE}/{u}</loc><lastmod>{TODAY}</lastmod></url>")
sm.append("</urlset>")
write("sitemap.xml", "\n".join(sm) + "\n")
print("built", len(urls), "pages")
