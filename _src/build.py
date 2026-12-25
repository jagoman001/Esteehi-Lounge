"""Builds the 4-page Esteehi Lounge site (index, menu, rooms, visit) into the repo root.

    python3 _src/build.py

All text, prices and rooms come from content.py. Styles: _src/base.css + _src/style.css, combined into assets/site.css.
"""
import json
from html import escape as e
from pathlib import Path
from urllib.parse import quote
import content as C

ROOT = Path(__file__).parent.parent

SITE = "https://esteehilounge.com.ng/"
VERSION = "5"
T = dict(
    fonts="family=Unbounded:wght@500;700;800&family=Inter:wght@400;500;600;700",
    hero="bar-1", tagline="Akute's after-hours address",
    lead="Football on the big screens, a DJ every weekend, and a hotel that never closes. Rooms from ₦20,000 a night.",
)

PAGES = [("index.html", "Home"), ("menu.html", "Menu"), ("rooms.html", "Stay"), ("visit.html", "Visit")]


_ADDR = {"@type": "PostalAddress", "streetAddress": "1, Tony Efe Close, Off Ijoko Road, Tipper Garage",
         "addressLocality": "Akute", "addressRegion": "Lagos State", "addressCountry": "NG"}
_ALL_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
LD = """<script type="application/ld+json">""" + json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "BarOrPub", "name": "Esteehi Lounge", "url": SITE, "logo": SITE + "assets/og-image.jpg", "image": SITE + "assets/img/exterior-1.jpg",
     "telephone": C.PHONES[0][1], "address": _ADDR, "servesCuisine": "Nigerian",
     "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": _ALL_DAYS[:4], "opens": "12:00", "closes": "23:59"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday", "Saturday"], "opens": "12:00", "closes": "03:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "12:00", "closes": "23:00"}]},
    {"@type": "Hotel", "name": "Esteehi Lounge Hotel", "url": SITE + "rooms.html", "image": SITE + "assets/img/duke-5.jpg",
     "telephone": C.PHONES[0][1], "address": _ADDR, "priceRange": "₦20,000 – ₦30,000 per night",
     "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": _ALL_DAYS, "opens": "00:00", "closes": "23:59"}]},
]}, ensure_ascii=False) + "</script>"


SEARCH = '<meta name="claude:search" content="Four-page website for Esteehi Lounge, a bar, canteen, hotel and night club in Akute, Lagos. Visitors browse the menu with prices, view and book six rooms, and find hours and directions. Dark violet and champagne gold nightlife design, like a modern lounge, club or boutique hotel site.">'


def naira(n):
    return "₦" + f"{n:,}"


SIZES = json.loads((Path(__file__).parent / "img_sizes.json").read_text())


def srcset(name):
    w, h, widths = SIZES[name]
    return ", ".join([f"assets/img/{name}-{x}.webp {x}w" for x in widths] + [f"assets/img/{name}.webp {w}w"])


def img(name, alt, cls="", eager=False, sizes="(max-width: 640px) 100vw, 33vw"):
    w, h, _ = SIZES[name]
    c = f' class="{cls}"' if cls else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><source type="image/webp" srcset="{srcset(name)}" sizes="{sizes}">'
            f'<img{c} src="assets/img/{name}.jpg" width="{w}" height="{h}" alt="{e(alt)}" {load} decoding="async"></picture>')


def wa(text):
    return f"https://wa.me/{C.WHATSAPP}?text={quote(text)}"


def head(t, page_title, desc, hero):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(page_title)}</title>
<meta name="description" content="{e(desc)}">
{SEARCH if page_title.startswith("Esteehi Lounge ·") else ""}
<meta name="theme-color" content="#13092b">
<link rel="icon" href="assets/favicon.svg?v={VERSION}" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png?v={VERSION}" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png?v={VERSION}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Esteehi Lounge">
<meta property="og:title" content="{e(page_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{t['fonts']}&display=swap">
<link rel="preload" as="image" type="image/webp" imagesrcset="{srcset(hero)}" imagesizes="(max-width: 820px) 100vw, 50vw" fetchpriority="high">
<link rel="stylesheet" href="assets/site.css?v={VERSION}">
{LD if page_title.startswith("Esteehi Lounge ·") else ""}
</head>
"""


def header(current):
    links = "".join(
        f'<a href="{f}"{" aria-current=page" if f == current else ""}>{label}</a>' for f, label in PAGES
    )
    return f"""<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="index.html"><img src="assets/logo-h.svg" width="412" height="144" alt="Esteehi Lounge, home"></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav id="nav">{links}<a class="btn small" href="{wa('Hello Esteehi Lounge, I would like to make a reservation.')}">Reserve</a></nav>
  </div>
</header>
"""


def footer(t):
    phones = "".join(f'<a href="tel:{tel}">{e(p)}</a>' for p, tel in C.PHONES)
    hours = "".join(f"<li><span>{d}</span><span>{h}</span></li>" for d, h in C.HOURS)
    links = "".join(f'<a href="{f}">{label}</a>' for f, label in PAGES)
    return f"""<footer class="foot">
  <div class="wrap foot-grid">
    <div>
      <a class="brand stacked" href="index.html"><img src="assets/logo-stacked.svg" width="330" height="500" alt="Esteehi Lounge"></a>
      <p>A place where comfort meets pleasure.</p>
    </div>
    <div><h4>Find us</h4><p>{'<br>'.join(C.ADDRESS)}</p></div>
    <div><h4>Call or WhatsApp</h4><p class="col">{phones}</p></div>
    <div><h4>Hours</h4><ul class="hours"><li><span>Hotel</span><span>Open 24/7</span></li><li class="lab">Lounge, bar & kitchen</li>{hours}</ul></div>
  </div>
  <div class="wrap foot-base"><span>© <span data-year>2026</span> Esteehi Lounge</span><nav>{links}</nav></div>
</footer>
<script src="assets/site.js?v={VERSION}" defer></script>
</body>
</html>
"""


def open_badge():
    return '<p class="open-now" data-open-now>Open today from 12pm</p>'


def page_home(t):
    exp = "".join(
        f"""<a class="exp" href="{href}">{img(pic, title)}<div><h3>{title}</h3><p>{e(text)}</p></div></a>"""
        for title, text, pic, href in C.EXPERIENCES
    )
    wk = "".join(
        f'<li><span class="day">{d}</span><strong>{e(n)}</strong><span>{e(x)}</span></li>' for d, n, x in C.WEEKEND
    )
    rooms = "".join(
        f"""<a class="mini-room" href="rooms.html#{k}">{img(f'{k}-{cov}', name + ' room')}<span>{name}</span><span>{naira(p)}</span></a>"""
        for k, name, p, kind, note, n, cov in C.ROOMS[:3]
    )
    gal = "".join(img(p, "Inside Esteehi Lounge", sizes="420px") for p in C.BAR_PHOTOS)
    return f"""<body class="home">
{header('index.html')}
<main>
<section class="hero">
  {img(t['hero'], 'Esteehi Lounge', 'hero-img', eager=True, sizes='(max-width: 820px) 100vw, 50vw')}
  <div class="wrap hero-copy">
    <p class="open-now is-open">Open 24/7</p>
    <h1>{t['tagline']}</h1>
    <p class="lead">{t['lead']}</p>
    <div class="ctas"><a class="btn" href="rooms.html">Book a room</a><a class="btn ghost" href="menu.html">See the menu</a></div>
  </div>
</section>

<section class="facts">
  <div class="wrap facts-in">
    <div><b>7</b><span>experiences under one roof</span></div>
    <div><b>24/7</b><span>hotel, rooms from ₦20,000 a night</span></div>
    <div><b>3am</b><span>last call, Friday and Saturday</span></div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="sec-head"><h2>One destination, every experience</h2><p>Eat, drink, play and sleep without leaving the building.</p></div>
    <div class="exp-grid">{exp}</div>
  </div>
</section>

<section class="band weekend" id="weekend">
  <div class="wrap weekend-in">
    <div><h2>The weekend starts here</h2><p>Football on the screens and a DJ until late. Doors open from 12pm, until 3am on Friday and Saturday.</p>
      <a class="btn" href="{wa('Hello Esteehi, I would like to reserve a table this weekend.')}">Reserve a table</a></div>
    <ol class="week">{wk}</ol>
  </div>
</section>

<section class="band" id="snooker">
  <div class="wrap">
    <div class="sec-head"><h2>Bar and snooker</h2><p>Cold drinks, live TV, a full-size table and good company.</p></div>
  </div>
  <div class="strip" tabindex="0" aria-label="Photos of the bar and snooker area">{gal}</div>
</section>

<section class="band rooms-teaser">
  <div class="wrap">
    <div class="sec-head"><h2>Stay the night</h2><p>Six single rooms, each with air conditioning and a TV.</p><a class="more" href="rooms.html">All rooms</a></div>
    <div class="mini-rooms">{rooms}</div>
  </div>
</section>

<section class="cta">
  <div class="wrap cta-in">
    <h2>Planning a party?</h2>
    <p>Our outdoor catering team brings the food, the drinks and the service to you.</p>
    <a class="btn" href="visit.html#catering">Ask about catering</a>
  </div>
</section>
</main>
{footer(t)}"""


def page_menu(t):
    chips = "".join(f'<a href="#{k}">{label}</a>' for k, label, _ in C.MENU)
    secs = []
    for k, label, groups in C.MENU:
        gs = []
        for g, items in groups:
            rows = "".join(
                f'<li><span class="n">{e(n)}{f" <em>{e(s)}</em>" if s else ""}</span><span class="dots"></span><span class="p">{naira(p)}</span></li>'
                for n, s, p in items
            )
            gs.append(f'<div class="mgroup"><h3>{e(g)}</h3><ul>{rows}</ul></div>')
        secs.append(f'<section class="mcat" id="{k}"><h2>{label}</h2><div class="mgrid">{"".join(gs)}</div></section>')
    return f"""<body class="menu-page">
{header('menu.html')}
<main>
<section class="page-hero">
  {img('bar-5', 'The bar shelf at Esteehi Lounge', 'hero-img', eager=True, sizes='(max-width: 820px) 100vw, 42vw')}
  <div class="wrap"><h1>Menu & prices</h1><p class="lead">Drinks from the bar and food from our kitchen, served all day.</p></div>
</section>
<div class="chips-bar"><div class="wrap chips-in">
  <nav class="chips">{chips}</nav>
  <label class="search"><span class="sr">Search the menu</span><input type="search" id="q" placeholder="Search, e.g. Guinness" autocomplete="off"></label>
</div></div>
<div class="wrap menu-body">
  {''.join(secs)}
  <p class="empty" id="empty" hidden>Nothing matches that search.</p>
  <p class="note">Prices in naira and may change. Ask your server for today's specials.</p>
</div>
</main>
{footer(t)}"""


def page_rooms(t):
    cards = []
    for k, name, price, kind, note, n, cov in C.ROOMS:
        order = [cov] + [i for i in range(1, n + 1) if i != cov]
        slides = "".join(img(f"{k}-{i}", f"{name} room, photo {j + 1} of {n}") for j, i in enumerate(order))
        cards.append(f"""<article class="room" id="{k}">
  <div class="gallery">
    <div class="slides" tabindex="0" aria-label="{name} room photos">{slides}</div>
    <button class="g-prev" aria-label="Previous photo">‹</button><button class="g-next" aria-label="Next photo">›</button>
    <span class="count">{n} photos</span>
  </div>
  <div class="room-body">
    <p class="kind">{kind}</p>
    <h2>{name}</h2>
    <p>{e(note)}</p>
    <p class="price"><b>{naira(price)}</b> per night</p>
    <a class="btn" href="#book" data-room="{name}">Book {name}</a>
  </div>
</article>""")
    opts = "".join(f'<option>{name} · {naira(p)}</option>' for k, name, p, *_ in C.ROOMS)
    return f"""<body class="rooms-page">
{header('rooms.html')}
<main>
<section class="page-hero">
  {img('duke-5', 'The Duke room', 'hero-img', eager=True, sizes='(max-width: 820px) 100vw, 42vw')}
  <div class="wrap"><h1>Rest in comfort</h1><p class="lead">Six single rooms, open 24 hours a day, every day. Each has air conditioning and a TV.</p></div>
</section>
<div class="wrap">
  <ul class="amen"><li>Open 24/7</li><li>Air conditioning</li><li>Smart TV</li><li>Single rooms</li><li>Bar and kitchen on site</li></ul>
  <div class="rooms">{''.join(cards)}</div>
</div>
<section class="band book" id="book">
  <div class="wrap book-in">
    <div><h2>Book your stay</h2><p>Send your dates and we will confirm on WhatsApp.</p>
      <p class="small">Prefer to call? <a href="tel:{C.PHONES[0][1]}">{C.PHONES[0][0]}</a></p></div>
    <form class="form" id="book-form" data-wa="{C.WHATSAPP}" data-kind="booking">
      <label>Room<select name="Room" id="room-select">{opts}</select></label>
      <div class="two"><label>Check-in<input type="date" name="Check-in" required></label>
      <label>Nights<input type="number" name="Nights" min="1" value="1" inputmode="numeric"></label></div>
      <label>Your name<input name="Name" required autocomplete="name"></label>
      <button class="btn" type="submit">Send on WhatsApp</button>
    </form>
  </div>
</section>
</main>
{footer(t)}"""


def page_visit(t):
    phones = "".join(f'<a href="tel:{tel}">{e(p)}</a>' for p, tel in C.PHONES)
    hours = "".join(f"<li><span>{d}</span><span>{h}</span></li>" for d, h in C.HOURS)
    return f"""<body class="visit-page">
{header('visit.html')}
<main>
<section class="page-hero">
  {img('exterior-2', 'Esteehi Lounge from the street', 'hero-img', eager=True, sizes='(max-width: 820px) 100vw, 42vw')}
  <div class="wrap"><h1>Come and see us</h1><p class="lead">Off Ijoko Road at Tipper Garage, Akute.</p></div>
</section>
<div class="wrap visit-grid">
  <div class="card"><h2>Address</h2><p>{'<br>'.join(C.ADDRESS)}</p>
    <p class="links"><a class="btn small" href="{C.MAPS_GOOGLE}">Google Maps</a><a class="btn small ghost" href="{C.MAPS_APPLE}">Apple Maps</a></p></div>
  <div class="card"><h2>Call or WhatsApp</h2><p class="col big">{phones}</p>
    <p class="links"><a class="btn small" href="https://wa.me/{C.WHATSAPP}">Chat on WhatsApp</a></p></div>
  <div class="card"><h2>Opening hours</h2><p class="open-now is-open">Hotel open 24 hours, every day</p><h3 class="sub">Lounge, bar & kitchen</h3>{open_badge()}<ul class="hours">{hours}</ul></div>
</div>
<section class="band book" id="catering">
  <div class="wrap book-in">
    <div><h2>Outdoor catering</h2><p>Parties, weddings, birthdays and corporate events. Tell us about your day and we will send a quote.</p>
      <p class="small">Jollof, ofada, swallow and soups, pepper soup, asun, grilled fish, and a full bar with staff.</p></div>
    <form class="form" id="cater-form" data-wa="{C.WHATSAPP}" data-kind="catering">
      <div class="two"><label>Event date<input type="date" name="Event date" required></label>
      <label>Guests<input type="number" name="Guests" min="10" value="50" inputmode="numeric"></label></div>
      <label>Type of event<select name="Event"><option>Birthday</option><option>Wedding</option><option>Corporate</option><option>Burial / memorial</option><option>Other</option></select></label>
      <label>Location<input name="Location" placeholder="Area or venue"></label>
      <label>Your name<input name="Name" required autocomplete="name"></label>
      <button class="btn" type="submit">Request a quote</button>
    </form>
  </div>
</section>
</main>
{footer(t)}"""


def bundle_css():
    import re
    css = "\n".join((Path(__file__).parent / f).read_text() for f in ("base.css", "style.css"))
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s*\n\s*", "\n", css).strip()
    (ROOT / "assets" / "site.css").write_text(css + "\npicture{display:contents}\n", encoding="utf-8")


def build():
    bundle_css()
    pages = {
        "index.html": ("Esteehi Lounge · Bar, kitchen, hotel & night club in Akute", T["lead"], page_home, T["hero"]),
        "menu.html": ("Menu & prices · Esteehi Lounge", "Drinks and Nigerian food menu with prices at Esteehi Lounge, Akute.", page_menu, "bar-5"),
        "rooms.html": ("Rooms · Esteehi Lounge", "Six single rooms from ₦20,000 a night at Esteehi Lounge, Akute, Lagos.", page_rooms, "duke-5"),
        "visit.html": ("Visit & catering · Esteehi Lounge", "Address, opening hours, phone numbers and outdoor catering.", page_visit, "exterior-2"),
    }
    for fname, (title, desc, fn, hero) in pages.items():
        (ROOT / fname).write_text(head(T, title, desc, hero) + fn(T), encoding="utf-8")
    print("built", ", ".join(pages))


if __name__ == "__main__":
    build()
