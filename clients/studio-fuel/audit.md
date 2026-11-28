# SEO Audit: Studio Fuel (studiofyul.com)

Date: 28 Nov 2026 · Target area: Delhi NCR, Bangalore, Hyderabad

## Summary
- Site health: technically clean. 32 pages crawled, all load fine (200), all indexable, all in the sitemap, all under 0.7 seconds.
- Keywords ranking now: not available (DataForSEO access blocked by IP whitelist, see Blockers)
- Linking domains: not available (same reason)
- Biggest problems:
  1. Two of the four core products have no page at all: **wax seals** and **wedding stationery**.
  2. **No schema markup** on the site, so Google and AI tools can't read the business, products or location as structured facts.
  3. **Rigid boxes**, a core product, has a thin main page (481 words) and **no Bangalore or Hyderabad page**.

## High priority (fix first)
| # | Issue | Why it matters | Affected URLs | Exact fix |
|---|---|---|---|---|
| H1 | No page for wax seals | Can't rank for a product the client sells | (none) | Create `/wax-seals/` (custom wax seals, wax seal stamps, wedding wax seals), 1,200+ words, real photos, FAQ, enquiry CTA |
| H2 | No page for wedding stationery | Only a passing "fine print / invitations" mention | (none) | Create `/wedding-stationery/` (wedding invitations, wedding cards, save the dates, menus, place cards), link to wax seals page |
| H3 | No schema anywhere | Weak local and AI-search signals | All pages | Add JSON-LD: `Organization` + `LocalBusiness` (Okhla address, phone, hours, geo) on home; `Product` / `Service` on product pages; `FAQPage` where FAQs exist; `BreadcrumbList` site-wide |
| H4 | Rigid boxes main page is thin | Core product page with 481 words loses to fuller competitor pages | /rigid-boxes/ | Expand to 1,500+ words: box styles, materials, finishes, MOQ, lead time, use cases, FAQ; link to the Delhi NCR rigid box page |
| H5 | No rigid box pages for Bangalore / Hyderabad | Target cities only covered for paper bags and "premium packaging" | (none) | Create `/rigid-boxes-bangalore/` and `/rigid-boxes-hyderabad/` with genuinely local content |

## Medium priority
| # | Issue | Why it matters | Affected URLs | Exact fix |
|---|---|---|---|---|
| M1 | City pages are close copies of each other | Same template and wording across 16 city pages can look like doorway pages and get ignored | /paper-bags-*/, /premium-packaging-*/ | For Bangalore and Hyderabad first: add city-specific content (delivery time to that city, local client work, local industries served, city FAQ). Keep Dubai/Abu Dhabi/Chennai etc. as they are for now (out of scope) |
| M2 | No Delhi NCR city split | Delhi NCR covered as one area; Gurgaon/Noida searches not targeted | /*-delhi-ncr/ pages | After keyword volumes come in, decide if Gurgaon and Noida pages are worth it; otherwise add Gurgaon / Noida / Faridabad / Ghaziabad sections + FAQs to the Delhi NCR pages |
| M3 | Home H1 has no keyword | "Packaging worth keeping." says nothing to Google | / | Keep the line as a tagline; make the H1 "Luxury Packaging, Rigid Boxes & Paper Bags Made in Delhi" (or similar after keyword data) |
| M4 | No llms.txt | AI tools look for it; /llm-info/ page exists but llms.txt does not | /llms.txt | Add /llms.txt summarising the business, products, locations and key URLs, pointing to /llm-info/ |
| M5 | Wedding stationery and wax seals not in navigation | Even once built, they need internal links | Header, footer, home "What we make" | Add both to the menu, footer and the home "What we make" block |

## Low priority
| # | Issue | Affected URLs | Exact fix |
|---|---|---|---|
| L1 | Meta descriptions slightly too long (161–178 chars) | /, /rigid-boxes/, /luxury-packaging-manufacturer-delhi-ncr/, /llm-info/, /sitemap/ | Trim to 150–155 characters |
| L2 | Title slightly too long (61 chars) | /sitemap/ | Shorten to under 60 |
| L3 | Heading levels skip | /locations/ | Fix order H1 → H2 → H3 |

## AI search readiness
| Check | Status | Fix |
|---|---|---|
| AI crawlers allowed in robots.txt | OK, all allowed | none |
| llms.txt | Missing | M4 |
| Content readable without JavaScript | OK, main content is in the HTML | none |
| Schema (Organization / LocalBusiness / FAQ / Product) | Missing | H3 |
| Clear answer-style content (FAQs, definitions) | Partial, long manufacturer pages have it | Add FAQs to product and city pages |

## Local SEO
| Check | Status | Fix |
|---|---|---|
| Name, address, phone on site | OK: D-48, Okhla Phase-I, New Delhi 110020 · +91 79827 29113 | Match exactly in schema and Google Business Profile |
| Google Business Profile linked | Not seen on site | Link GBP from footer/contact, check it's verified |
| Pages for each target city | Delhi NCR: yes (6 manufacturer pages). Bangalore, Hyderabad: paper bags + premium packaging only | H5, M1 |

## Current pages
| Product | Main page | Delhi NCR | Bangalore | Hyderabad |
|---|---|---|---|---|
| Paper bags | /paper-bags/ (2,454 words) | /paper-bags-manufacturer-delhi-ncr/ | /paper-bags-bangalore/ | /paper-bags-hyderabad/ |
| Rigid boxes | /rigid-boxes/ (481 words) | /rigid-box-manufacturer-delhi-ncr/ | missing | missing |
| Wax seals | missing | missing | missing | missing |
| Wedding stationery | missing | missing | missing | missing |

## Competitors
Not available yet (needs DataForSEO access).

## Blockers
- DataForSEO returns "IP not whitelisted". Rankings, backlinks, competitors and all keyword volumes are blocked until the OpenSEO server's IP is allowed at app.dataforseo.com/api-access.
