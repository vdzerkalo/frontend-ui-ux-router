---
name: unslop
description: "Detection pass for generic, templated, AI-looking UI and robotic UI copy, web (Next.js/React/Tailwind) and native (Expo/React Native). Use when a screen or page 'looks AI-made', 'generic', 'slop', 'templated', 'cookie-cutter', 'soulless', or the text sounds like a chatbot; before calling a screen finished; when auditing a landing page, dashboard, app screen, empty/error state or microcopy. Українською: «виглядає як ШІ», «шаблонно», «безлико», «роботизований текст», «звучить як чатбот», «прибери ШІ-слід». Finds unchosen defaults and fixes them by removal or precision; never adds tokens, a palette or a house style."
---

# Unslop

A read-only detection pass, then minimal fixes. Slop is a default nobody chose: the generic hero, the gradient, the three identical cards, the string that narrates the screen. Each tell below is a question, "did a person choose this, or did a default fill it?". A "yes, a default" is a finding. A choice recorded in the project's design docs is not.

## Order of authority

1. The project's own design-system, native-UX and copy skills and docs win: their tokens, components, voice, and any look they chose on purpose (rounded cards, glass, warm palette, an emoji in a notice).
2. This skill adds only a detection pass and a fix direction. It never introduces tokens, fonts, a palette or a new house style. In an existing product, distinctiveness comes from precision and removal.
3. In a greenfield build, the brief decides; use `frontend-design` or `taste-skill` for direction and this skill as the finishing check.

## Workflow

**Pass 1, detect (change nothing).**
1. Read the project's design docs first and list what is deliberately kept.
2. Look at the rendered result at shipped sizes (browser screenshot, simulator), light and dark, with real or worst-case data. Source alone cannot show most tells.
3. Walk the visual tells below, then every user-facing string with [references/copy.md](references/copy.md).
4. Record each finding as `where | tell | evidence`. Score by distinct tells: 0 clean, 1-2 mild, 3+ sloppy. Count a tell once however many times it repeats.

**Pass 2, fix.**
- Prefer removing: delete the label, badge, card, glow, caption, second button. Then make it precise: a real number, a named action, the actual cause of an error.
- Never fix slop by adding decoration, a new colour, or a clever line. Replacing a default with a different default (purple gradient for grey-Inter) is still slop.
- Reuse existing components and tokens. If none fit, report the gap instead of inventing one.
- After the fix, re-look at the rendered screen. Record any tell kept on purpose, and why, in the feature doc so the next audit does not re-flag it.

For an independent read, hand [references/audit-brief.md](references/audit-brief.md) to a reviewer subagent with the code, not your conclusions.

## Visual tells

**Hierarchy and layout**
- Remove colour: do size, weight and space alone still show what matters? If not, finding.
- More than one primary action on a screen or sheet, or every action at the same weight.
- Two or three controls for one value (chips, stepper and field all set the same thing).
- The same number or fact shown twice on one screen; a delta with no baseline ("+12%" against what); a figure the product cannot compute.
- Siblings with different gaps or row heights; spacing off the scale.
- Hero: centred headline, subline, two buttons, picture below, and the headline would fit any product if the name were swapped.
- Three or four identical feature cards (icon, bold title, vague line); a big-number metric row; social proof with no source.
- A subtitle that repeats its heading; a closing section that repeats the hero.

**Colour and gradient**
- A gradient on a headline, a number or a logo; blurred blobs, orbs or a radial glow behind content.
- Accent used on more than one or two things per screen, or on borders and badges as pure decoration.
- Grey or semi-transparent text on a coloured fill instead of that fill's own ink.
- Violet/indigo-to-blue gradient or cyan on near-black as the "brand". The newer default is grey Inter on white or near-black with one brand button, equally generic.

**Type**
- A small uppercase or letter-spaced label (eyebrow/kicker) above a heading; 01/02/03 numbering where order carries nothing.
- A greeting used as a page title ("Welcome back!") instead of naming the page or period.
- Many weights and sizes with no rhythm; changing numbers not tabular, so neighbours jump.
- Monospace or display type used as costume with no function.

**Icons and emoji**
- Emoji or Unicode glyphs standing in as icons, status marks or label decoration.
- More than one icon family, stroke or size on a row; icons off a common column.
- An icon that repeats the label beside it and adds nothing.

**Cards and containers**
- A card around content that needs no container, or a card inside a card.
- A side-stripe border, a coloured halo shadow, glass on glass. A shadow should mean height, not style.
- A native or shared piece (sheet, picker, segmented control, list row, empty state, search field) redrawn by hand when the system or project already has one.
- A pill above the H1 ("New", a sparkle); a "Pro/New/Beta" badge or status dot not bound to real state.
- Radius on one box and the border on another, so the stroke dies at the corners; the same radius on buttons, cards, inputs and badges.
- A status box whose border, fill and text are one hue; an icon sitting in a tile tinted with its own colour, on every row.
- A big soft shadow on a small card, or a hairline plus a big shadow on the same card.

**Motion**
- The same fade-up on every section, parallax, or a scroll takeover with no quick exit.
- Entrance animation on every list load; a bouncy overshoot or whole-card scale on tap.
- Animation that explains nothing and ignores Reduce Motion.

**States and data realism**
- A centred spinner over content that has a shape (use a skeleton of that shape), or two loaders for one wait.
- Placeholder images hot-linked from public CDNs (`unsplash.com`, `picsum.photos`, `placehold.co`) left in shipped UI; `lorem ipsum`, "Feature one / two / three", "sample content".
- Invented or raw numbers (`$123,456`, `[X]`, "10,000+", "10× faster", "99.9% uptime" with no source), mixed formats on one page; stock-photo or AI-drawn screens instead of a real capture; text baked into an image.
- A form that says thanks and sends nothing; an email capture at the end of every page; a dated promise without a year.
- Charts: legend where a direct label works, a title that names the chart type, gridlines louder than the data, a rainbow of series.
- Empty or error states with no cause and no next step.

**App and dashboard honesty**
- A control that does nothing, a nav item with no destination, a filter that filters nothing.
- An internal screen that opens with a marketing hero, or a dashboard that opens with a KPI-card row instead of the one decision the user came to make.
- A stat card padded with a sparkline or icon; a chart with no question (the title should be the question it answers); table columns nobody decides on.
- A filler activity feed, a "Today" rail, progress or diagnostic numbers (elapsed time, counts, connection dots) that no one acts on.
- Mobile that is the desktop layout shrunk; touch rows under 44px.

## Guardrails

- A clean screen is a valid result: report "nothing to cut" and stop. Do not invent findings.
- Never delete an accessible name (aria-label, alt, sr-only text) when cutting visible copy.
- Copy that comes from i18n files or a CMS is changed at its source, not patched in the component.
- Upstream checklists ship scanners and installers. This skill runs none of them and installs nothing; English-only prose rules (em-dash bans, straight quotes, word lists) are not applied to other languages.

## False-positive guard

Several common "tells" are valid choices: rounded cards, soft glass on a control layer, tinted neutrals, one emoji in a notice, a bento grid. Flag only what nobody chose. Sterile, over-cleaned output (everything stripped to grey) is also a tell: removal must leave something specific to this product. Screenshot test: if someone outside the project could not tell which product a screenshot comes from, it is still a template; keep or add the one detail only this product would have (a real spec, a store-specific status, a shortcut hint).

## References

- [references/copy.md](references/copy.md): UI-copy tells, language-neutral, with Ukrainian and English sections.
- [references/audit-brief.md](references/audit-brief.md): reusable brief for a reviewer subagent.

Written in our own words from public checklists; no upstream text or scripts are vendored. Based on ideas from unslop by Damir Sokolovsky (heydamir/unslop, CC BY 4.0, https://github.com/heydamir/unslop), yetone/kill-ai-slop (Apache-2.0), miqdadbadjuber/anti-slop, felipebasurto/unslop-ui, Nutlope/hallmark, marcosnovo/unslop-design, LeoStehlik/no-slop-ui, cursor/plugins pstack unslop, blader/humanizer (all MIT), gabelul/pixelslop (Apache-2.0), nexu-io/open-design `craft/anti-ai-slop.md` (Apache-2.0, itself adapted from referodesign/refero_skill, MIT). Commits read: see the router's UPSTREAMS.md.
