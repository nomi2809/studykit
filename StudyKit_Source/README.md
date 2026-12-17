# StudyKit — student tools for chodabhai.cv

A lightweight, original static website for students. It includes eight calculators, unique crawlable HTML pages, explanatory examples, a privacy page, terms, an about page, and a custom 404 page. No database, authentication, external APIs, ads, analytics or paid dependencies are needed for the initial version.

## What to choose

- **Recommended for a long-term website:** Put this entire project in a GitHub repository and connect that repository to Cloudflare Workers Builds (static assets) or Cloudflare Pages with Git integration.
- **Fastest demo / manual option:** Upload the separate direct-upload ZIP, which contains only the prebuilt contents of `dist/`. Pages Direct Upload projects cannot later be converted to Git-integrated Pages projects, so use Git integration now if you intend to keep updates automated.

## Files

```
site.json                   Website name and canonical HTTPS origin
src/tools.json              Tool definitions and unique explanatory content
src/styles.css              Responsive shared layout
src/app.js                  Calculator formulas and browser interactions
build.py                    Dependency-free static HTML generator (Python 3)
dist/                       Prebuilt uploadable site (12 indexable pages + 404)
wrangler.jsonc              Workers Static Assets deployment configuration
tests/                      Calculation and HTML consistency checks
.github/workflows/check.yml  GitHub Actions validation
ROADMAP.md                  SEO, monetization and multi-site plan
```

**Important:** Do not upload the entire source archive as a direct-hosting asset ZIP. Upload the separate direct-upload ZIP, or select the output directory `dist` in a Git-integrated deployment. This prevents source project files from being exposed as public assets.

## A. GitHub + Cloudflare (recommended)

### 1. Create the GitHub repository

1. Extract the source archive.
2. Create a new repository, for example `studykit`, in your GitHub account.
3. Upload all extracted files and folders to the repository root (including `.github`; some file managers hide dotfiles). The repository root should contain `build.py`, `site.json`, `src/` and `dist/`.
4. Use the `main` branch and commit your files. If you already use Git locally:

```sh
git init
git add .
git commit -m "Launch StudyKit"
git branch -M main
git remote add origin https://github.com/YOUR-GITHUB-USERNAME/studykit.git
git push -u origin main
```

### 2. Deploy through Workers Builds or Pages Git integration

Cloudflare currently recommends Workers Builds for new Git-connected web apps. A prebuilt copy of the static site is included, so builds can run with no additional application dependencies.

**Workers Static Assets:** In Workers & Pages, create a Worker from the GitHub repository. Use these project settings:

- Production branch: `main`
- Root directory: repository root
- Build command: `python3 build.py` (or leave blank if deploying the committed prebuilt `dist/` files)
- Deploy command: `npx --yes wrangler deploy`

The included Wrangler configuration serves `dist/` as static assets. No request-processing Worker script is needed. After deployment, visit the preview URL. Add the custom domain through the Worker settings / domains and routes. The domain must be eligible for Cloudflare custom-domain attachment. If necessary, see the official guide: https://developers.cloudflare.com/workers/configuration/routing/custom-domains/

**Cloudflare Pages + Git** (if you choose Pages):

- Connect the repository from the Pages project creation settings.
- Production branch: `main`
- Framework preset: None
- Build command: `python3 build.py` (or leave blank to serve the committed output)
- Build output directory: `dist`
- Root directory: repository root

After successful deployment, inspect the preview at the assigned `.pages.dev` domain.

Official documentation:
- Pages Git integration: https://developers.cloudflare.com/pages/get-started/git-integration/
- Workers Builds settings: https://developers.cloudflare.com/workers/ci-cd/builds/configuration/
- Workers Static Assets: https://developers.cloudflare.com/workers/static-assets/

### 3. Attach your domain

This project uses **https://chodabhai.cv** for all canonical URLs and the sitemap.

- Before making DNS changes, confirm you own/control chodabhai.cv and preserve any existing mail/website DNS records.
- For an apex domain on Pages, add the domain to your Cloudflare account as a zone and change nameservers at the domain registrar to the pair Cloudflare provides, if not already using Cloudflare DNS.
- In the Pages project open **Custom domains** and add `chodabhai.cv`. For Workers use the Worker custom-domain configuration.
- Allow DNS and TLS activation, then verify HTTPS works.
- If using www, configure it to redirect to the canonical apex domain. If the preview domain remains publicly accessible, use a supported production redirect or noindex configuration when practical rather than letting duplicate hosts compete.
- Do not create arbitrary DNS changes if the domain already serves another site. Use a subdomain and change `site.json` in that case.

Pages domain instructions: https://developers.cloudflare.com/pages/configuration/custom-domains/

## B. Direct upload (quick, manual deployment)

1. In Cloudflare Pages select the option to create/upload prebuilt assets if present in your account.
2. Upload **StudyKit_Direct_Upload.zip** (the archive has `index.html` at its root).
3. Deploy, inspect the generated Pages URL, and then attach the domain as above.
4. If direct upload is unavailable in your dashboard, use Git integration or the Workers route above.

Official guide: https://developers.cloudflare.com/pages/get-started/direct-upload/

**Important:** This option is separate from Git integration. Do not create a manual project first if your goal is automatic deploys on every GitHub push.

## C. Local development

Requires Python 3; Node.js is needed for the calculator unit tests only.

```sh
python3 build.py
python3 -m http.server 8000 --directory dist
```

Open http://localhost:8000/ in your browser. Use the local HTTP server rather than opening the HTML file directly, because the site uses domain-root-relative paths.

Tests:

```sh
node tests/calculators.test.js
python3 tests/site_test.py
```

To update the website, edit the files in `src/` or change the name/domain in `site.json`, run `python3 build.py`, run tests, and commit both the edited source and regenerated `dist/`. The GitHub workflow checks that committed output matches the source.

## D. SEO launch checklist

- Verify the final HTTPS domain in Google Search Console (use its DNS ownership verification instructions).
- Submit `https://chodabhai.cv/sitemap.xml` after the site is live.
- Confirm the home and each calculator can be discovered via normal clickable links.
- Use URL inspection for the homepage and representative calculator pages; verify Google can access them and that the canonical matches the live domain.
- Check mobile usability, loading performance and browser console errors on the deployed site.
- Do not submit domain placeholders, preview-domain URLs, empty pages or duplicate URL versions.
- Update pages with information and examples that are genuinely useful to students; avoid automated keyword-stuffed or slightly duplicated pages.
- Keep all university-specific formula claims verified against official university information. The current CGPA conversion is a customizable example, not a claim of official rules.

Included in the code: unique title/description per page, canonical tags, crawlable content and links, semantic headings, sitemap, robots.txt, social-sharing metadata, WebSite/WebApplication and breadcrumb structured data. Structured data alone does not guarantee enhanced search results.

Official resources:
- SEO fundamentals: https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- Sitemap submission: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- Search Console: https://search.google.com/search-console

## E. Monetization

Start with genuinely useful tools and establish traffic. Once the site meets the relevant age, content and policy requirements, apply to an ad network such as AdSense. The site does not contain fake publisher IDs, ad tags or ads.txt. Add actual publisher details only after following the network's instructions. Provide accurate privacy information, add any legally required consent controls, and revise the Content-Security-Policy to allow only the required trusted ad/analytics endpoints before adding scripts. Keep ads away from calculator inputs/buttons/results to avoid accidental clicks.

AdSense eligibility: https://support.google.com/adsense/answer/9724

Revenue and search ranking are uncertain, and domain renewals or services outside free limits can cost money. No income is promised.

## Verification status

The static generator and 18 calculation assertions ran successfully, along with checks of all 13 HTML pages for unique titles, canonical URLs, form label references, and internal links. A live-browser visual/interactivity test could not be completed in the build environment because the Chromium executable was unavailable. Please check deployed pages on mobile and desktop before public launch. No GitHub repository, Cloudflare project, DNS record, or AdSense account has been created or modified.
