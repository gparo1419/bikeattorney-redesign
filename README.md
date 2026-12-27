# BikeAttorney.com redesign

Staging build of the new site: the homepage plus 108 inner pages. Plain HTML, CSS and JavaScript.

- `index.html` page content
- `css/styles.css` styles
- `css/pages.css` menu and inner page styles
- `js/site.js` menu, forms and videos (every page)
- `js/main.js` homepage only: checklist, crash types, event filters
- `tools/` page content and the generator. It is not published to the website.

## Editing inner pages

Full article text is in `tools/articles/*.md` (carried over from the live site and corrected for Massachusetts law). Short sections, graphics, videos, tips and FAQs are in `tools/content/*.txt`, and firm pages in `tools/firm.py`. Edit those, then run `python3 tools/build.py`. Do not edit the inner `.html` files by hand: the next build replaces them. The homepage is edited directly in `index.html`; the build only refreshes its menu and links. Extra sections for the newer pages (e-bikes, equipment, injuries, claims) are in `tools/more.txt`. Phrases that link automatically to a page are in the `PHRASES` list in `tools/build.py`.

State and city pages, the 50-state table, the bike shops page and the settlement worksheet come from `tools/states.py`. Edit the facts in `tools/states_data.txt`, `tools/states_text.txt` and `tools/cities_data.txt`. LAUNCH: an attorney must check each state's law and decide how out-of-state inquiries are handled.

In the text files: D is the search description, A the opening answer, G the graphic, V the video (start with @ID for a real YouTube video), T the advocate tip (R Richard, P Peter), Q a question and answer, R related pages.
- `assets/` logo, badges and photos

## Forms

Forms check entries but send nothing until `FORM_ENDPOINT` is set at the top of `js/site.js`.

## Before launch

Search the project for `LAUNCH`. Remove the preview banner and the `noindex` tag, add the headshots, and have an attorney review the legal copy, case results and claims.

## Staging is hidden from search engines and AI crawlers

Three things do this. All must be undone at launch, or the live site will not appear in search:

1. `vercel.json` sends an `X-Robots-Tag: noindex` header with every file.
2. `robots.txt` blocks known AI crawlers.
3. The `robots` meta tag on every page (in `index.html` and `tools/build.py`).

Do not add `Disallow: /` for all bots while staging. Search engines have to load the page to see the noindex instruction.

## Where the content came from (checked Dec 27, 2026)

- Case results: bikeattorney.com/case-results.html. - Bios: bikeattorney.com and jeffreysglassman.com.
- Event dates: each organizer's own site. Past events drop off by themselves.

## Also before launch

- Replace "Attorney review pending" with the reviewer's name once each page is approved.
- Fill in or remove video and advocate tip placeholders.
- Replace the draft privacy and cookie pages with the approved policies.
- Add the canonical tags noted in each page, then submit `sitemap.xml`.
- `vercel.json` holds the 301 redirects for old page addresses.
- Add VideoObject schema when videos have a publish date.

## Dangerous roads, crash hot spots, and rides pages
- `tools/places.py` builds them. Fatal-crash figures: `tools/fars_cyclist_2019_2024.csv` (NHTSA FARS), read by `tools/crash.py`.
- City injury-crash figures (Boston, New York, Chicago, San Francisco, Los Angeles, Austin) are typed in `INJ` and `XJ` in `places.py`, read December 27, 2026. Refresh yearly.
- Rides: `tools/rides_text.txt`. Events: `tools/events_2027.json` (Cycle for Change calendar). Refresh every winter.
