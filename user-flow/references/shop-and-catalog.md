# Shops and catalogs

Read when the job is browsing, filtering, searching, choosing or buying. `../SKILL.md` covers the general flow, states, undo and errors; this file adds only what is specific to a shop. These are starting defaults: the project's rules, its business model (for example B2B with mandatory accounts) and the contracts of its carriers and payment providers win.

## Catalog and filters

- Show what is applied as removable chips, with one "clear all". Show the result count, and on a phone put it on the button that closes the filter sheet.
- Do not let people filter into nothing: disable options that would return zero, or show their counts.
- Filtering narrows, sorting orders: two controls, two names.
- Long value lists get a search inside the group and a sensible order; groups people rarely use start collapsed.
- Filter state in the URL is a UX need; which of those URLs may be indexed is an SEO decision. Ask, do not guess.
- An old link whose filters now match nothing is, by default, an empty list with the filters visible and a way to clear them. Show a missing page only if the project's SEO policy says so; even then keep the filters and the way to clear them.
- "Show more" with real page URLs beats endless scroll: position, footer and links survive.
- Highlight a recommended option if useful; never cut the assortment to make choosing easier.
- A few ready entry points above the list (new, popular, on sale) help people who do not know what to filter yet. They are shortcuts built from real data, never a cut of the assortment.
- Back undoes the last filter or sort change and the controls show it; it does not throw the person out of the list. Forward brings the change back. A filter sheet applied with one button is one step back, not one per checkbox.
- When loading the list fails, say so and offer a retry; choosing the same filters again must ask again.

## Search

- Zero results: offer a corrected query if there is a good candidate, then related categories, then popular items, so there is always something left. Hide sorting and page-size controls that act on nothing.
- Check typos, a wrong keyboard layout and transliteration with real words from this shop before calling them missing.
- Open every link the search panel and the empty state offer: a hand-written list of popular categories goes stale and sends people to a missing page.

## Product

- Name, price, availability and the buy action read first; the buy action stays reachable while scrolling on a phone.
- Nothing on the screen outweighs the buy action (visual weight: `../../floors.md` §2). Stock and discount still read in greyscale.
- Suggest from what the person already did (viewed, fits what is chosen, the saved city) without asking them to set anything up (rules: `../../floors.md` §3).
- Every variant has a visible name. An unavailable one is visibly inactive and says why.
- Long descriptions may be collapsed; the specs people compare may not. On a phone rebuild a spec table vertically instead of shrinking it.
- Stock counts, timers, views and ratings come from data or do not appear.

## Cart and checkout

- Every screen tells the same truth about money. Say delivery is free only when the buyer pays nothing; if the cost is not known yet, say when it will be.
- For each delivery option show the expected arrival date or range when the carrier or the shop's own data gives one, not only the shipping speed; never invent it.
- Prefer buying without an account and offer one after the order. A saved list, comparison or cart stays usable for a guest, and a login wall says why it is there and keeps their work.
- If the server limits a field, the form states the same limit and says at the field what to shorten before the order is sent (`../../floors.md` §3: typing is never cut, the button stays active). A comment refused after that is a lost order.
- Group fields by contacts, delivery and payment, normally in one column. Show two or three options openly instead of hiding them in a dropdown.
- A dependent field (region after country, pickup point after city) stays visible and says what to fill first.
- Do not reject real names: apostrophes, hyphens, spaces, two letters. Restrict characters only where a carrier or bank requires it, and say so by the field.
- Disabling the button stops a double tap, not a double order. Creating an order or payment must be idempotent on the server; confirm that in code.

## Check what you changed

Walk only the parts the task touched, as a guest on a phone: an empty filter result (an old link or test data) and the way back, a nonsense search, a variant change, Back and Forward after two filter changes, add, remove and undo, the checkout form with required fields empty. Never place a real order. At each step the person should know what happened, what it costs and what to do next.
