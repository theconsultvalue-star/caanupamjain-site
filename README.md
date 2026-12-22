# caanupamjain.com

Each article is one file in `posts/`. It goes live on its `date` at about 8:37 am India time.

- **Add an article:** copy any file in `posts/`, change the top part and the text, and give it a date.
- **Stop an article:** change its date, or add `draft: true` to the top part.
- **Change the site name, email or topics:** edit `site.yml`.
- **Preview on a computer:** `pip install -r requirements.txt`, then `python build.py --all`. Open `_site/index.html`.
- **Pictures:** every article needs `static/images/<article file name>.png`, 1200 x 630, and an `image_alt` line. The site will not publish without them.
