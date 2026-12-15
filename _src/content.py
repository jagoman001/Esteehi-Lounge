# All Esteehi Lounge content in one place. Edit here, then run: python3 build.py

PHONES = [("+234 905 522 6835", "+2349055226835"), ("0906 500 2476", "09065002476"), ("0905 819 7229", "09058197229")]
WHATSAPP = "2349055226835"
ADDRESS = ["1, Tony Efe Close, Off Ijoko Road,", "Tipper Garage, Akute,", "Lagos State, Nigeria."]
MAPS_GOOGLE = "https://maps.google.com/?q=1+Tony+Efe+Close+Off+Ijoko+Road+Akute+Lagos"
MAPS_APPLE = "https://maps.apple.com/p/RqoD2tmIZmFX41"

# day index: 0=Mon ... 6=Sun ; hours as (open, close) 24h, close past midnight = +24
# Lounge, bar and kitchen hours. The hotel is open 24/7.
HOURS = [("Mon – Thu", "12pm – 12am"), ("Fri – Sat", "12pm – 3am"), ("Sunday", "12pm – 11pm")]

EXPERIENCES = [
    ("Bar", "Premium wines, whiskeys, gins, vodka, bitters, cold beers and soft drinks.", "bar-4", "menu.html#drinks"),
    ("Canteen", "Authentic Nigerian dishes: jollof, ofada, soups, swallow and pepper soup, made fresh daily.", "bar-2", "menu.html#food"),
    ("Hotel", "Six single rooms, open 24/7, from the Duchess to the Duke. From ₦20,000 a night.", "duke-5", "rooms.html"),
    ("Night club", "A DJ every weekend, plus live football on the screens.", "bar-1", "#weekend"),
    ("Hookah lounge", "Premium shisha sessions in assorted flavours, made for slow evenings.", "bar-3", "visit.html"),
    ("Snooker", "A full-size table under the TV. Play, relax and compete with friends.", "snooker-1", "#snooker"),
    ("Outdoor catering", "We bring Esteehi to your party, wedding or corporate function.", "exterior-2", "visit.html#catering"),
]

WEEKEND = [
    ("Football", "Live matches on the screens", "Catch the big games with cold drinks and good company."),
    ("DJ", "DJ on the decks", "Music through the night, until 3am on Friday and Saturday."),
]

MENU = [
    ("drinks", "Drinks", [
        ("Wine", [("Baron Romero", "", 8000), ("Baron Devall", "", 8000), ("Four Cousins", "", 12000), ("Andre Rosé", "", 12000), ("Andre Brut", "", 12000)]),
        ("Whiskey", [("Best Whiskey", "Large", 12000), ("Best Whiskey", "Small", 3000), ("Royal Circle", "Large", 12000), ("Royal Circle", "Small", 3000),
                     ("Captain Morgan", "Large", 15000), ("Captain Morgan", "Small", 4000), ("Jack Daniel's", "", 50000), ("William Lawson", "", 25000)]),
        ("Gin", [("Chelsea", "Large", 10000), ("Chelsea", "Medium", 2000), ("Gordon's", "Large", 15000), ("Godson", "Small", 3000)]),
        ("Vodka", [("Ciroc", "", 80000), ("Smirnoff", "Large", 12000), ("Smirnoff", "Small", 3000)]),
        ("Rum, brandy, champagne & cream", [("Elliot Rum", "", 15000), ("St-Remy Brandy", "", 20000), ("Moët Champagne", "", 120000),
                                            ("Best Cream", "Large", 16000), ("Best Cream", "Small", 4000)]),
        ("Bitters", [("Action Bitter", "Large", 7000), ("Action Bitter", "Medium", 1500), ("Long Jack", "Large", 7000), ("Long Jack", "Medium", 1500),
                     ("Kolaq", "", 1500), ("Orijin", "Large", 9000), ("Orijin", "Pet bottle", 2000), ("Orijin Beer", "", 1500)]),
    ]),
    ("beer", "Beer & stout", [
        ("Beer", [("Trophy", "", 1200), ("Goldberg", "", 1200), ('"33" Lager', "", 1200), ("Desperados", "", 1500), ("Heineken", "", 2000)]),
        ("Stout", [("Guinness Stout", "Large", 2000), ("Guinness Stout", "Medium", 1500), ("Guinness Stout", "Small", 1200),
                   ("Legend Stout", "", 1500), ("Trophy Stout", "", 1500), ("Goldberg Black", "", 1500)]),
    ]),
    ("soft", "Soft & energy", [
        ("Soft drinks", [("Fanta / Coke / Sprite", "", 700), ("Pepsi", "", 700), ("Fayrouz", "", 1000), ("Hollandia", "Large", 3500), ("Yoghurt", "", 1000)]),
        ("Energy drinks", [("PowerHorse", "", 4000), ("Red Bull", "", 4000), ("Monster", "", 2500), ("Fearless", "", 800), ("Predator", "", 800), ("Supa Komando", "", 800)]),
        ("Malt", [("Malta Guinness", "", 1000), ("Martina", "", 1000), ("Amstel Malta", "", 1200)]),
    ]),
    ("food", "Food", [
        ("Rice & noodles", [("Jollof rice, beef & plantain", "", 3000), ("Jollof rice & turkey", "", 8000), ("Jollof rice & chicken", "", 7000),
                            ("Jollof rice & fish", "", 2500), ("Ofada rice & beef", "", 3000), ("Noodles & eggs", "", 2500)]),
        ("Swallow", [("Poundo & beef", "", 3000), ("Poundo & fish", "", 2500), ("Semo & beef", "", 2500), ("Semo & fish", "", 2500),
                     ("Garri & beef", "Egusi", 2000), ("Garri & beef", "Ogbono", 2500), ("Garri & fish", "Efo riro", 4000),
                     ("Garri & fish", "Egusi", 2500), ("Garri & fish", "Ogbono", 3000)]),
        ("Specials", [("Assorted pepper soup", "", 3000), ("Turkey pepper soup", "", 8000), ("Chicken pepper soup", "", 6000),
                      ("Grilled fish", "", 15000), ("Asun", "", 5000)]),
    ]),
]

# (key, name, price per night, kind, note, number of photos, cover photo index)
ROOMS = [
    ("duke", "Duke", 30000, "Premium single room", "Our premium room, with wardrobe, smart TV, walk-in shower and soft cove lighting.", 9, 5),
    ("duchess", "Duchess", 20000, "Cosy single room", "Calm teal linens, TV and soft ambient lighting for a restful night.", 5, 1),
    ("dad", "Dad", 20000, "Standard single room", "Work desk and chair, wall TV and air conditioning.", 4, 3),
    ("mama", "Mama", 20000, "Standard single room", "Feature lighting, a seating corner and air conditioning.", 4, 1),
    ("lildad", "Lil Dad", 20000, "Standard single room", "Bright room with mood lighting, TV and wardrobe.", 6, 5),
    ("lilmom", "Lil Mom", 20000, "Standard single room", "Compact and comfortable, with TV, work table and air conditioning.", 4, 3),
]

BAR_PHOTOS = ["bar-1", "bar-2", "bar-3", "bar-4", "bar-5", "snooker-1", "snooker-2"]
