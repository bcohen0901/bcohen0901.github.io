# Personal website

Built with [Quarto](https://quarto.org) and hosted on GitHub Pages.

## Edit
- Pages are the `.qmd` files (Markdown). Colors and fonts are in `styles.scss`, and the menu is in `_quarto.yml`.
- To update your CV, edit `~/Desktop/Brandon Cohen CV 2026.docx`, then run `./update-cv.sh`. It exports the Word file to PDF and re-renders the site.

- Each page's banner picture is set by `banner:` at the top of its `.qmd` file. The pictures are drawn from average-face landmarks by `banner-art/make_banners.py`.

## Preview locally
    quarto preview

## Publish
    quarto render
    git add -A && git commit -m "Update site" && git push

GitHub Pages serves the rendered `docs/` folder.

## First-time setup
1. On GitHub, create a public repo named `bcohen0901.github.io`.
2. In this folder:
       git init && git add -A && git commit -m "Initial site"
       git branch -M main
       git remote add origin https://github.com/bcohen0901/bcohen0901.github.io.git
       git push -u origin main
3. On the repo page, go to Settings → Pages → Source: "Deploy from a branch", then choose Branch `main` and folder `/docs`.
4. The site goes live at https://bcohen0901.github.io.

## Custom domain (optional)
1. Buy a domain, e.g. from Cloudflare or Namecheap.
2. In Settings → Pages → Custom domain, enter it.
3. Add the DNS records GitHub shows you.
4. Add a `CNAME` file containing the domain to `resources` in `_quarto.yml`.
5. Update `site-url` in `_quarto.yml`.
