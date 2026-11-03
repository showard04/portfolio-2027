# Sloan Howard · Personal website

A responsive, buildless personal website titled “Sloan's World,” with a personal introduction and portrait on the welcome screen. A compact top navigation, open introduction, and small profile card give the site a distinct notebook-inspired layout. The section menu uses a staggered card grid on desktop and a simple grid on mobile, with readable Lora headings and DM Sans body text.

`dist/index.html` is the welcome screen. Its Enter link fades directly into the card menu at `dist/portfolio.html`, with separate pages for About, Experience, Education, Projects, Community, and Contact. Experience, project, and community cards expand using native HTML details elements. The welcome fade uses a small progressive-enhancement script in `dist/transition.js`, respects reduced-motion preferences, and preserves normal link behavior without JavaScript. No installation is required.

Edit content and page templates in `scripts/render-pages.py`, then run `python3 scripts/render-pages.py`. Edit `dist/layout.css` for the current layout and typography, layered over `dist/minimal.css`. Static output is committed in `dist/` for direct hosting.

Serve locally with `python3 -m http.server 4173 --directory dist` and visit http://localhost:4173.

The supplied portrait is stored in `dist/assets/sloan.jpg`. Its visual framing uses `object-fit` and `object-position` in `dist/layout.css`.
