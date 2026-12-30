# Website of Abdelaadim Srhayri

A static site in Arabic (`docs/`) and English (`docs/en/`).

- `content.py` holds all the text, in both languages.
- `build.py` turns it into pages. Run `python build.py` after every edit.
- Links to papers: add the title and address to `LINKS` in `content.py`. For a page that only presents a book, use `ABOUT_LINKS`.
- Videos: add a line to a series in `VIDEO_SERIES`, at the end of `content.py`.
- `docs/` is the finished website. This is the folder to host.
- `docs/assets/style.css` holds colours, type and layout.

To preview: `python -m http.server 8123 --directory docs`, then open http://localhost:8123

Once the address is known, set `SITE_URL` in `content.py` and rebuild. This adds
the sitemap, link previews and the Arabic/English language tags for search engines.
