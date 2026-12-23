# caanupamjain.com: how to work on this site

Educational blog for salaried people and business owners in India. Static site: `build.py` turns `posts/*.md` and `site.yml` into `_site`. GitHub Actions publishes on every push to `main` and every morning at about 8:37 am India time. A blog goes live when its `date` arrives.

## Blogs
- One file per blog: `posts/<short-name>.md`. Top part: `title`, `date`, `image_alt`, `topic` (must be in `site.yml`), `summary`, `question`. Optional: `sources` as `[name, url, text]`, `downloads` as `[file, label]` (file goes in `static/`; put `[[downloads]]` in the text where the box should appear), `draft: true` to pause.
- Quote any title or summary that contains a colon.
- Style: plain words, short sentences, one question per blog, a worked example in rupees with checked arithmetic, common mistakes, a checklist. Made-up people and figures are examples only.
- News blogs (topic "News and views"): check facts on the web first, list the pages opened under `sources`, say clearly what is proposed and what is law, and put the opinion in `<div class="view" markdown="1">` with the heading `## My view`.
- Run `python build.py --all` before every push. It must succeed.

## Pictures
- Every blog needs `static/images/<short-name>.jpg`, 1200 x 630, and `image_alt`.
- The picture must show the blog's main idea, not decoration. Add a scene to `tools/pictures/scenes.html` in the same style (blue and white, one small green accent on the thing that matters), then use `tools/pictures/make.py`. Look at the draft before making the final.

## Rules
- Do not write "LLB", "business consultant" or any other qualification or title for the owner. The heading stays "CA Anupam Jain".
- No self-praise, client claims, testimonials or invitations to hire. Education only.
- Never put passwords, keys or private details here. This project is public.
- Commit as `theconsultvalue-star <327375468+theconsultvalue-star@users.noreply.github.com>` and push to `main`.
- Do not change anything that already works. The domain also runs other live services. Never change nameservers, DNS records or hosting settings unless the owner approves that exact change, after you have listed everything that uses the domain and what could stop working.
