"""Builds the 4-page Esteehi Lounge site in three design directions.

    python3 build.py

Writes gold/, daylight/ and afterdark/ (index, menu, rooms, visit) from content.py.
Every direction uses the same markup; its look comes from its own CSS file.
"""
from html import escape as e
from pathlib import Path
from urllib.parse import quote
import content as C

ROOT = Path(__file__).parent

THEMES = {
    "gold": dict(
        letter="A", name="Gold Hour",
        fonts="family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;700",
        hero="bar-2", tagline="Where every moment is an experience",
        lead="Fine drinks, Nigerian kitchen, six private rooms and a weekend that runs until 3am. All under one roof in Akute.",
    ),
    "daylight": dict(
        letter="B", name="Akute Daylight",
        fonts="family=Syne:wght@600;700;800&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700",
        hero="exterior-1", tagline="Eat, drink, stay and play in Akute",
        lead="Esteehi is a bar, canteen, hotel and night club in one brick building off Ijoko Road. Come for lunch, stay for the band.",
    ),
    "afterdark": dict(
        letter="C", name="After Dark",
        fonts="family=Unbounded:wght@500;700;800&family=Inter:wght@400;500;700",
        hero="dad-4", tagline="Akute's after-hours address",
        lead="Live band Sundays, artists Saturdays, club nights Fridays. Then a room upstairs from ₦20,000 when you're done.",
    ),
}

PAGES = [("index.html", "Home"), ("menu.html", "Menu"), ("rooms.html", "Stay"), ("visit.html", "Visit")]


def naira(n):
    return "₦" + f"{n:,}"


def img(name, alt, cls="", eager=False):
    load = "eager" if eager else "lazy"
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="../assets/img/{name}.jpg" alt="{e(alt)}" loading="{load}" decoding="async">'


def wa(text):
    return f"https://wa.me/{C.WHATSAPP}?text={quote(text)}"


def head(t, page_title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(page_title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#000000">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{t['fonts']}&display=swap">
<link rel="stylesheet" href="../assets/base.css">
<link rel="stylesheet" href="style.css">
</head>
"""


def header(current):
    links = "".join(
        f'<a href="{f}"{" aria-current=page" if f == current else ""}>{label}</a>' for f, label in PAGES
    )
    return f"""<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="index.html" aria-label="Esteehi Lounge home"><span class="b1">Esteehi</span><span class="b2">Lounge</span></a>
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
      <a class="brand" href="index.html"><span class="b1">Esteehi</span><span class="b2">Lounge</span></a>
      <p>A place where comfort meets pleasure.</p>
    </div>
    <div><h4>Find us</h4><p>{'<br>'.join(C.ADDRESS)}</p></div>
    <div><h4>Call or WhatsApp</h4><p class="col">{phones}</p></div>
    <div><h4>Hours</h4><ul class="hours">{hours}</ul></div>
  </div>
  <div class="wrap foot-base"><span>© <span data-year>2026</span> Esteehi Lounge</span><nav>{links}</nav></div>
</footer>
<a class="sample-tag" href="../index.html">Sample {t['letter']} · {t['name']} · see all samples</a>
<script src="../assets/site.js" defer></script>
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
    gal = "".join(img(p, "Inside Esteehi Lounge") for p in C.BAR_PHOTOS)
    return f"""<body class="home">
{header('index.html')}
<main>
<section class="hero">
  {img(t['hero'], 'Esteehi Lounge', 'hero-img', eager=True)}
  <div class="wrap hero-copy">
    {open_badge()}
    <h1>{t['tagline']}</h1>
    <p class="lead">{t['lead']}</p>
    <div class="ctas"><a class="btn" href="rooms.html">Book a room</a><a class="btn ghost" href="menu.html">See the menu</a></div>
  </div>
</section>

<section class="facts">
  <div class="wrap facts-in">
    <div><b>7</b><span>experiences under one roof</span></div>
    <div><b>6</b><span>rooms from ₦20,000 a night</span></div>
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
    <div><h2>The weekend starts here</h2><p>Three nights, three moods. Doors open from 12pm.</p>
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
    <div class="sec-head"><h2>Stay the night</h2><p>Six named rooms, each with air conditioning and a TV.</p><a class="more" href="rooms.html">All rooms</a></div>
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
  {img('bar-5', 'The bar shelf at Esteehi Lounge', 'hero-img', eager=True)}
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
  {img('duke-5', 'The Duke room', 'hero-img', eager=True)}
  <div class="wrap"><h1>Rest in comfort</h1><p class="lead">Six named rooms above the lounge, each with air conditioning and a TV.</p></div>
</section>
<div class="wrap">
  <ul class="amen"><li>Air conditioning</li><li>Smart TV</li><li>Bar and kitchen downstairs</li></ul>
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
  {img('exterior-2', 'Esteehi Lounge from the street', 'hero-img', eager=True)}
  <div class="wrap"><h1>Come and see us</h1><p class="lead">Off Ijoko Road at Tipper Garage, Akute.</p></div>
</section>
<div class="wrap visit-grid">
  <div class="card"><h2>Address</h2><p>{'<br>'.join(C.ADDRESS)}</p>
    <p class="links"><a class="btn small" href="{C.MAPS_GOOGLE}">Google Maps</a><a class="btn small ghost" href="{C.MAPS_APPLE}">Apple Maps</a></p></div>
  <div class="card"><h2>Call or WhatsApp</h2><p class="col big">{phones}</p>
    <p class="links"><a class="btn small" href="https://wa.me/{C.WHATSAPP}">Chat on WhatsApp</a></p></div>
  <div class="card"><h2>Opening hours</h2>{open_badge()}<ul class="hours">{hours}</ul></div>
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


def build():
    for key, t in THEMES.items():
        out = ROOT / key
        out.mkdir(exist_ok=True)
        meta = {
            "index.html": ("Esteehi Lounge · Bar, kitchen, hotel & night club in Akute", t["lead"], page_home),
            "menu.html": ("Menu & prices · Esteehi Lounge", "Drinks and Nigerian food menu with prices at Esteehi Lounge, Akute.", page_menu),
            "rooms.html": ("Rooms · Esteehi Lounge", "Six rooms from ₦20,000 a night at Esteehi Lounge, Akute, Lagos.", page_rooms),
            "visit.html": ("Visit & catering · Esteehi Lounge", "Address, opening hours, phone numbers and outdoor catering.", page_visit),
        }
        for fname, (title, desc, fn) in meta.items():
            (out / fname).write_text(head(t, title, desc) + fn(t), encoding="utf-8")
    print("built", ", ".join(THEMES))


if __name__ == "__main__":
    build()
