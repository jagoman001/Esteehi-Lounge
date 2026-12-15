# Esteehi Lounge website source

The site is four pages in the repository root: `index.html`, `menu.html`, `rooms.html`, `visit.html`.
Do not edit those by hand. Change the text, prices, rooms or phone numbers in `_src/content.py`, then run:

    python3 _src/build.py

Styles: `assets/base.css` (layout) and `assets/style.css` (colours and fonts). Photos: `assets/img/`.
Booking and catering forms open WhatsApp with the guest's details filled in.
GitHub Pages does not publish this `_src` folder.

## Photos
Master photos live in `_src/photos/` at high quality. To add or replace one, put a large, sharp JPEG there
(same name to replace), then run `python3 _src/images.py` and `python3 _src/build.py`.
The site's photos are made from the masters in one step, so they are only compressed once.
