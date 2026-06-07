# Information Experts — Brand Skill Project

This repo holds the Information Experts brand Skill for Claude, the public landing page that
explains and distributes it, and the sample deliverables built with it.

## What's in here

```
IE-Brand-Project/
├── site/                         ← the website (Cloudflare Pages publish directory)
│   ├── index.html                   landing page: how to use + downloads
│   ├── IE-Brand-Assets-Kit.zip      full kit download (skill + all assets & images + guides)
│   ├── information-experts-brand-guidelines.skill   one-click installable skill
│   └── _headers                     makes the .zip / .skill download cleanly on Pages
├── skill/
│   └── information-experts-brand-guidelines/   ← source of the Skill (edit here, then repackage)
├── deliverables/                 ← sample work produced with the skill (decks, PDF, guide)
└── .github/workflows/deploy.yml  ← OPTIONAL CI deploy (most people won't need it)
```

The live site only serves the `site/` folder. Everything else is source/reference.

## Deploy to Cloudflare Pages (via GitHub) — recommended path

This is the no-secrets, point-and-click route. ~5 minutes.

### 1. Put this on GitHub

The project ships as a **git bundle** (`IE-Brand-Project.bundle`, sitting next to this folder) —
a single file containing the repo with its first commit already made. Clone it on your Mac to get
a clean repository, then push:

```bash
# 1. clone the bundle into a fresh repo (full history, branch: main)
git clone IE-Brand-Project.bundle ie-brand-skill
cd ie-brand-skill

# 2. create an empty repo on github.com (no README), then point at it and push
git remote add origin https://github.com/<your-username>/ie-brand-skill.git
git push -u origin main
```

(With the GitHub CLI it's one line: `gh repo create ie-brand-skill --public --source=. --push`.)

> The `IE-Brand-Project/` folder also contains the same files if you'd rather work in it directly.
> It has a partial `.git` from the build sandbox — if you go that route, run `rm -rf .git` inside
> the folder first, then `git init`. Using the bundle above avoids that entirely.

### 2. Connect it to Cloudflare Pages

1. In the Cloudflare dashboard go to **Workers & Pages → Create → Pages → Connect to Git**.
2. Pick the `ie-brand-skill` repository.
3. Build settings:
   - **Framework preset:** None
   - **Build command:** *(leave empty)*
   - **Build output directory:** `site`
4. **Save and Deploy.** Cloudflare builds and gives you a URL like
   `https://ie-brand-skill.pages.dev`. Send that link to the client.

Every future `git push` to `main` redeploys automatically.

### 3. (Optional) Custom domain

In the Pages project → **Custom domains**, add something like `brand.informationexperts.com`
and follow the CNAME prompt.

## Updating the site or the skill later

- **Edit the skill:** change files under `skill/information-experts-brand-guidelines/`, then
  repackage it (the skill ships a packager, or zip the folder so the inner `SKILL.md` is at the
  top) and drop the new `.skill` and refreshed `IE-Brand-Assets-Kit.zip` into `site/`.
- **Edit the page:** edit `site/index.html`.
- Commit and push — Cloudflare redeploys.

## Notes

- The two downloads are ~19 MB (.zip) and ~9 MB (.skill) — under GitHub's and Cloudflare Pages'
  per-file limits, so committing them to the repo is fine. If you'd rather not keep binaries in
  git, host them on **GitHub Releases** or **Cloudflare R2** and point the two links in
  `index.html` at those URLs instead.
- `.github/workflows/deploy.yml` is only needed if you want to deploy via GitHub Actions with a
  Cloudflare API token instead of the dashboard connection. Delete it if you use the dashboard
  route.

---
Information Experts · Practical Services. Measurable Impact. · informationexperts.com
