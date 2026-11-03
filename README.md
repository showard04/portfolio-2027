# Sloan Howard · Personal website

A responsive, buildless personal website titled “Sloan's World,” with the subtitle “I like to build things that help people.” The matcha sidebar provides navigation across all pages, with readable Lora headings and DM Sans body text. On smaller screens, the sidebar becomes a compact navigation panel above the content.

`dist/index.html` is the welcome screen. Its Enter link opens the card menu at `dist/portfolio.html`, with separate pages for About, Experience, Education, Projects, Community, and Contact. Experience, project, and community cards expand using native HTML details elements. No JavaScript or installation is required.

Edit content and page templates in `scripts/render-pages.py`, then run `python3 scripts/render-pages.py`. Edit `dist/editorial.css` for the current sidebar layout and typography, layered over `dist/minimal.css`. Static output is committed in `dist/` for direct hosting.

Serve locally with `python3 -m http.server 4173 --directory dist` and visit http://localhost:4173.
