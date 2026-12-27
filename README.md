# BikeAttorney.com redesign

Staging build of the new homepage. Plain HTML, CSS and JavaScript, no build step.

- `index.html` page content
- `css/styles.css` styles
- `js/main.js` menu, forms, checklist, videos and event filters
- `assets/` logo, badges and photos

## Forms

Forms check entries but send nothing until `FORM_ENDPOINT` is set at the top of `js/main.js`.

## Before launch

Search the project for `LAUNCH`. Remove the preview banner and the `noindex` tag, replace the placeholder results, bios, headshots and events, and have an attorney review the legal copy and claims.

## Staging is hidden from search engines and AI crawlers

Three things do this. All must be undone at launch, or the live site will not appear in search:

1. `vercel.json` sends an `X-Robots-Tag: noindex` header with every file.
2. `robots.txt` blocks known AI crawlers.
3. The `robots` meta tag in `index.html`.

Do not add `Disallow: /` for all bots while staging. Search engines have to load the page to see the noindex instruction.
