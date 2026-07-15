# Dennis Sanchez — Portfolio Site

A static site (no build step) — plain HTML/CSS, ready for GitHub Pages.

## Structure

```
portfolio_site/
├── index.html                              # Main résumé/landing page
├── style.css                               # Shared styles for the whole site
├── generate_resume.py                      # Regenerates the PDF resume (run locally, not needed to deploy)
├── assets/
│   └── Dennis_Sanchez_Resume.pdf           # Downloadable resume
└── projects/
    ├── jasmine-ice-cream-manager.html      # Deep-dive case study
    └── soccer-transfer-analyzer.html       # Project page
```

## Deploying to GitHub Pages (free)

1. Create a new repository on GitHub. If you name it `<your-username>.github.io` exactly,
   it becomes your root personal site at `https://<your-username>.github.io`. Any other name
   works too — it'll just live at `https://<your-username>.github.io/<repo-name>`.
2. Push everything in this folder to that repository (the contents, not the `portfolio_site`
   folder itself — `index.html` should sit at the repo root):
   ```
   git init
   git add .
   git commit -m "Initial portfolio site"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<repo-name>.git
   git push -u origin main
   ```
3. On GitHub: go to the repo's **Settings → Pages**, set **Source** to "Deploy from a branch",
   branch `main`, folder `/ (root)`, then **Save**.
4. GitHub gives you a live URL within a minute or two (shown right on that Settings → Pages
   screen once it's ready).

## Updating content later

- **Résumé text**: edit directly in `index.html` (and re-run `generate_resume.py` if you want
  the downloadable PDF to match — requires `pip install reportlab` locally).
- **Add a new project**: copy `projects/soccer-transfer-analyzer.html` as a template, edit the
  content, then add a new `.project-card` block in `index.html` linking to it.
- **Real screenshots**: once you have screenshots of the Jasmine Ice Cream Manager running,
  drop them into `assets/` and reference them with an `<img>` tag in
  `projects/jasmine-ice-cream-manager.html` — the case study currently uses a diagram instead
  since none existed yet.
- **Soccer Transfer Analyzer repo**: once that project has a public repo, add a link/button
  near the top of `projects/soccer-transfer-analyzer.html` the same way the résumé's GitHub
  link works.

## Custom domain (optional, later)

GitHub Pages supports a custom domain for free (you'd just pay your domain registrar).
Settings → Pages → "Custom domain" once you have one — ask if you want help with that later.
