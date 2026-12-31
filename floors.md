# Floors: what every UI must meet, whichever sibling runs

Universal minimums for any product, web or native. They hold no colours, tokens, names or brand voice: the project's own skill and docs decide those and win over this file. A stricter project rule always stays. If a project rule is weaker than a law, WCAG or a platform rule named here, do not choose silently: tell the owner. An orchestrator hands this file to the subagent together with the sibling's path; a reviewer uses it as a checklist. Skip the sections the change does not touch.

## 1. Before you design

- One line: when [situation], the person wants [outcome], so that [benefit]. If you cannot write it, ask or state the assumption.
- Check the code first: is it already built, partly built, or built differently on purpose?
- Redesign for a reason you can name (a failed task, a complaint, a measured drop), not for a new look.
- Platform patterns before inventions: the system's sheet, picker, menu, back gesture and share.

## 2. Hierarchy, buttons, spacing

- One primary action per screen or sheet; at most three levels (primary, secondary, text).
- One thing on a screen is the heaviest, normally the primary action. Size, contrast, saturation, detail and empty space all add weight, so a small bright sticker can beat a large pale button. Check on a blurred screenshot.
- Space between groups is larger than space inside a group. Group with space and proximity first, a card or a line second.
- Nested corners are concentric: inner radius = outer radius − the gap, never below 0; use the platform's concentric shape where it has one.
- Targets: 44 × 44 pt on iOS, 48 dp on Android, at least 24 × 24 CSS px on the web, or smaller if a 24 px circle centred on it meets neither another target nor the circle of another small target (WCAG 2.5.8, AA; exempt: targets inside a sentence, unchanged browser controls, an equivalent control on the page that is large enough, an essential or legally required look), and 44 for touch. Padding around a small icon counts only if it is tappable.
- A thing that is not tappable does not look tappable, and the reverse. Prefer an enabled control that explains on tap what is missing; disable only when that is clearer, with the reason beside it. Disabling while a request runs is fine.
- Icons in one row or set: one family, one style (filled or outline), one visible stroke. Visible stroke = `strokeWidth` × rendered size ÷ viewBox size, so a 24-unit icon with stroke 2 drawn at 16 px shows 1.33 px; match the result, not the attribute. A filled and an outline version of one icon keep the same footprint.
- An icon that seems off-centre: check in this order the row's alignment, the icon's box, its size, then the drawing. Nudge by pixels only when the drawing itself is uneven. A gap inside an icon is transparent, not painted in the background colour. Judge next to the real text, in both themes and at the largest text size.

## 3. Input and search

- A visible label on every field; a placeholder is an example, not the label. The error sits by the field and says how to fix it; typed text is never cleared. Do not flag a field before the person has finished it; once flagged, clear the error as soon as the value is valid.
- The control fits the data: a native date or time picker, a stepper with presets for small amounts, all options visible when there are 2–4, the right keyboard (`inputmode`, `autocomplete`), show / hide for a password.
- Ask only for what this step uses, and say why you need a personal fact. Prefill what is known; never ask twice for the same thing in one process, unless it is a security check or no longer valid (WCAG 3.3.7, A). State limits (size, format, count) before the attempt.
- A limit on words is stated from the start, in the field's hint. The count comes near the limit (from about 75–80 %) and past it says by how much the text is over. A limit far above what people write may skip the hint, but a screen reader still hears it on entering the field. Use the server's own number, counted its way (outer spaces, emoji).
- The limit never cuts what was typed or pasted, and the send button stays active: over the limit a press sends nothing, says what to shorten and returns to the field. `maxlength` / `maxLength` drops the tail of a paste without a word, so keep it for codes, dates and digits.
- What was typed stays as typed: refuse or explain a bad value, never silently turn it into another (`1,5` must not become `15`). Accept the decimal separator of the person's language. An optional number has three states, empty, invalid and valid; empty is not zero.
- A draft survives leaving and coming back. While a save or send runs, either lock the field or keep what is typed meanwhile: after saving, clear only the version that was saved, not what was typed since. Never keep passwords, codes or card data in a draft.
- One value has one control per screen.
- Repeat work costs one tap: recent items, last value, «same as last time». A suggestion says in words why it is here («you chose this last time»), comes from what the person did before, within the consent they gave, and does not move or reorder while it is on the screen.
- Search: recents before typing, results from local data at once, tolerance for typos, the matching part of a suggestion marked by weight as well as colour, the query kept in the field. «Nothing found» repeats the query and offers the next step (create, broaden, clear a filter).
- Voice, camera and gesture are shortcuts: each has a text or button path to the same result. Everything done by dragging also works with plain taps or clicks (WCAG 2.5.7, AA); a keyboard key, a screen-reader action or another swipe is not that alternative. Exempt: a drag that is the point of the function, and scrolling the system does unchanged.
- Sign-in needs no memory or puzzle test without another way (WCAG 3.3.8, AA): allow paste, password managers and codes filled by the system.

## 4. Actions and feedback

- One press = one result: guard against a double tap, a retry and a second device; a repeated request must not write twice.
- Reversible → do it and offer Undo. Irreversible or costly → ask, and the buttons name the acts («Delete 3 items» / «Keep»), never Yes / No. Deleting an account or many records first lists what goes, what stays and any time to recover it.
- An alert or a confirmation has at most three actions (Apple HIG «Alerts»). On iOS a choice about something the person just started, such as Save, Leave without saving, Keep editing, is an action sheet or the project's own sheet, not an alert. More choices belong in a menu or a list. This is not a cap on options anywhere else: never hide real options to reach three.
- A toast is short, has one place, and never carries the only copy of an error. Its action also lives somewhere without a time limit, or the person can turn off, adjust or extend the time (WCAG 2.2.1); a longer fixed time is not enough.
- Say «saved» or «sent» only after it is true.
- AI output that will be stored or sent is an editable draft with its uncertainty visible; the person confirms. Put the AI action next to the thing it changes, not only in a chat. Long AI answers come in short paragraphs and lists.

## 5. States and waits

- Every surface that loads or accepts data has five states: loading, empty, error, populated, edge (a very long title, a missing optional field, 1 000+ results, a one-character or symbols-only search, the longest supported language, the largest text size). Offline is a sixth where the product works offline.
- An error says what happened, why if known, and what to do next, and keeps the input; an error is never shown as an empty state. An empty state has one next action and no blame.
- Skeleton for a whole view of known shape, a spinner for one part, a busy label in the button for one action. One indicator per wait. (That a skeleton feels faster is not proven.)
- A looped indicator suits about 2–10 s. Past about 10 s show real progress (percent, count or a named step) or, when the work cannot report any, honest words; never an invented percent. (NN/g.)
- While the length is unknown the indicator runs until the work ends, and something true changes beside it: the words or the time since the start. Store that start with the job, so coming back goes on counting. Reserve room for the longest line, so Cancel does not move.
- The person can leave a long wait. Offer Cancel only if it really stops the work; otherwise let it finish in the background and keep the result. Keep the input and the request's identity; report a failure only when it is known or the flow's own timeout ends; an uncertain paid or stored request is recovered, not sent again as new, and is never described as «nothing was charged».
- Work that passes through three or more links (device, network, server, an outside service, storage, payment) gets one failure table before the code: `user-flow/SKILL.md` §4.

## 6. Motion

- Reduced motion: remove movement on an axis (translate, scale, rotate, parallax) and keep a short opacity or colour crossfade where the change still has to be seen. The View Transitions API does NOT honour `prefers-reduced-motion` by itself: add the media query to its pseudo-elements or skip `startViewTransition`.
- Motion is never the only signal of a change: pair it with text, colour or position.
- A skeleton shimmer runs only until the content lands; an auto-advancing carousel has pause, stop or hide from the start; anything non-essential that moves, blinks or scrolls by itself longer than 5 s beside other content needs pause, stop or hide; content that updates by itself needs that, or a control of how often, from the start (WCAG 2.2.2, level A); ambient motion stops on route change; no more than 3 flashes per second (WCAG 2.3.1).
- A celebration (confetti, sparkle) fires once, and only where the project allows celebrations at all.
- Spring «default» differs per library (Motion's default physics spring bounces, React Spring's is close to critically damped). Choose bounce on purpose; UI state changes get little or none.

## 7. Charts and numbers

- The title says what is measured, the unit and the span, not the chart type. One question per chart.
- Bars for separate amounts, a line for change over time, a donut only for three or four labelled parts of one whole, a table when people compare exact values.
- Bars start at zero. A scale that does not start at zero shows its bounds. Missing data is a gap, not a zero. A smoothed line is labelled and drawn with the raw data, not instead of it.
- Points sit at their real dates, uneven gaps included; a curve never rises or dips beyond the data. Changing the period changes title, data and axis together. With no data or one point, say so or show the value; do not draw a trend.
- Series differ by label, pattern or place, not only by colour. A screen reader gets the chart's type, what the axes show, the bounds and the main message in values, not adjectives; on Apple platforms prefer an Audio Graph. The exact values can be read somewhere.
- Number columns: aligned to the end, tabular digits, one precision per column, the unit in the header or beside each value.

## 8. Accessibility

- Text contrast 4.5:1 (3:1 from 24 px, or 18.66 px bold); whatever is needed to recognise a control and its state, meaningful graphics and the focus indicator 3:1; a button's outline counts only if nothing else shows it is a button (WCAG 1.4.3, 1.4.11; decoration and disabled controls are exempt). Measure on the real background, in both themes.
- A control hidden only by opacity or moved off screen still takes focus: remove it from focus and from the screen reader too. A custom button answers both Enter and Space.
- Meaning never by colour alone. Check on a greyscale screenshot: selected, error, warning, disabled and every status or chart series must still read, through text, an icon, a fill, a shape or the weight of a line. Everything works with a keyboard and a screen reader, with text at 200 % (WCAG 1.4.4), at a width of 320 CSS px without scrolling in two directions (1.4.10; maps, data tables and the like are exempt) and at the largest system text size.
- The focused control is never fully hidden by a sticky bar, a toast or our own keyboard bar (WCAG 2.4.11, AA). A saved state, a result count, progress or an error is announced without moving focus (4.1.3, AA). On the web nothing is lost with line height 1.5, paragraph spacing 2 em, letter spacing 0.12 em and word spacing 0.16 em all at once (1.4.12, AA). Help that repeats across pages keeps the same relative order (3.2.6, A).
- Limits are permanent, temporary and situational: one hand busy, sun on the screen, a migraine, noise, tiredness. Walk the main flow once one-handed.

## 9. Honest by design

Refuse these, and say so when a brief asks for them:

- hidden costs, a total shown late, a cancel path harder than the sign-up, consent or marketing pre-ticked, consents bundled together;
- invented urgency, scarcity, reviews or counts;
- shame, guilt or fear in a reminder, an opt-out («No, I hate saving money») or a mascot;
- streaks that burn and public ranking where the subject is health, body, money or learning under stress;
- session replay or heatmaps on health, payment, message or identity screens without explicit consent and masking.

A subscription or paid step shows the real charge, the period, the renewal and how to cancel before the tap.

## 10. First run

Keep three things apart: **enrolment** (what the law or the product cannot start without: age, consent, account), **set-up** (what makes the first result better; optional and skippable), **tour** (shown in the place where it helps, in small pieces, never asked for). Only enrolment stands before the first useful result, unless the project decides on a short skippable set-up there. A flow of two or more steps shows where the person is; a single screen does not.

## 11. Using outside advice

A video, article, checklist or another skill gives candidates, not rules. For each: does the project forbid it → drop; is it already done → name the place; does the platform differ → the platform wins; otherwise propose it with the screen, the problem and the cost. Rank what is left by impact and effort: quick wins first, big work planned separately, low impact at high cost dropped. A palette or a number from a video is unverified until you measure it.

## 12. Last look

Look at the rendered result at its real sizes, light and dark, with worst-case data. Walk it as a newcomer, one-handed, offline, and pressing the main button twice. Cover the logo: if the screen could belong to any product, one specific detail is missing (inside an existing product, not a new style).

(§5–§6 partly adapted from Open Design, Apache-2.0. Sources: `UPSTREAMS.md`.)
