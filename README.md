# Lidiya Schneider — Teaching Portfolio

A static, English-language, multipage professional portfolio. No build step, server, sign-in or subscriptions.

## Open locally
Unzip the archive. Open index.html in a browser. All pages use relative links and the portfolio PDF is included.
Optional local web server: `python -m http.server 8000` from the extracted root, then open http://localhost:8000.

## Publish on GitHub Pages
1. Create a new repository (e.g. `teaching-portfolio`).
2. Upload the **contents** of this archive to the repository root, preserving the directory structure (including .nojekyll). Do not upload only the ZIP file.
3. In repository Settings → Pages, select Deploy from a branch; select main and /(root), then Save.
4. After deployment, open the URL shown in Pages settings. For a project repository, the usual URL is https://USERNAME.github.io/teaching-portfolio/.
5. Check all pages and the PDF download on the published site.

## Important before publishing publicly
The contact page displays the approved email; the supplied PDF also contains the approved telephone number. Confirm that you want these details publicly accessible. Verify permission to publish any supplied images and learning materials. The examiner video is intentionally absent until rights and anonymisation are confirmed. The writing lab link is the supplied external URL; its availability is independent of this site.

## Editing
Edit the relevant index.html page. Shared design: assets/style.css; interactions: assets/app.js. Replace the included PDF with the same filename to update it. The website is structured for later translation into German; no German translation is included in this edition.

## Specification-driven development
See .specify/memory/constitution.md and specs/001-portfolio/{spec,plan,tasks}.md. This uses the GitHub Spec Kit workflow manually; the official CLI could not be installed in the execution environment. https://github.com/github/spec-kit

## Verification
Run `python tests/static_check.py` from the root. Run `node tests/interaction_check.js` for dependency-free interaction logic checks. For optional browser testing, install Playwright and its Chromium browser first (`pip install playwright`, `python -m playwright install chromium`), then run `python tests/browser_check.py`. The browser test opens a local test server; no deployment is required.
