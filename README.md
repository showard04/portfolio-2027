# Sloan Howard · Personal website

A responsive, buildless personal website with a minimal matcha palette and subtle pixel details. `dist/index.html` is the welcome screen. Its Enter link opens the card menu at `dist/portfolio.html`, with separate pages for About, Experience, Education, Projects, Community, and Contact. Experience, project, and community cards expand using native HTML details elements. No JavaScript or installation is required.

Edit content and page templates in `scripts/render-pages.py`, then run `python3 scripts/render-pages.py`. Edit `dist/minimal.css` for all page styles. Static output is committed in `dist/` for direct hosting.

Serve locally with `python3 -m http.server 4173 --directory dist` and visit http://localhost:4173.
