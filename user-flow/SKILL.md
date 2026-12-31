---
name: user-flow
description: "Design or fix a user flow end to end: the path a person takes to finish one job across screens, sheets and states. Use for onboarding, sign-up, checkout, logging/entry flows, settings, multi-step forms, error and empty states, 'too many taps', 'users get lost', 'feels clunky', or before building any feature with more than one screen. Produces a flow map, a state matrix and a cut list, then hands visuals to frontend-design and motion to emil-kowalski."
---

# User Flow

A flow is good when the person finishes their job in the fewest decisions, never loses work, always knows where they are, and recovers from every failure without help. Visual polish cannot rescue a bad flow; fix the flow first.

For a shop (catalog, filters, search, product, cart, checkout) also read `references/shop-and-catalog.md`.

## 1. Name the job

Write one line each, from the user's side, before touching any screen:
- **Who and where:** the real person and context (one hand on a phone in a queue, desk with keyboard, first visit vs. tenth).
- **Job:** the outcome they want, in their words ("log my lunch"), not the feature name.
- **Entry points:** every way in (tab, deep link, push notification, widget, share, empty state, error).
- **Done:** the observable end state, and where they land after it.

## 2. Map the current path and count

List every step as `screen/sheet → user action → system response`. For each step count **taps, typed fields, decisions, waits, and screen changes**. Mark each step as essential, mergeable, defaultable or removable. Draw it as a short Mermaid flowchart when it has branches.

When people or systems work behind the screens (orders, delivery, support), add two columns per step: what staff do and which system answers. Every wait or failure there needs a state on the screen (the failure table in §4).

## 3. Cut

Apply in order, and stop when the next cut costs clarity:
1. **Remove** steps that exist for the system, not the user (confirmations of reversible actions, choices with one sane answer).
2. **Default** what can be inferred (last used value, time of day, locale, the most common choice). Show the default, let it be changed in place.
3. **Merge** adjacent steps into one screen when they share one decision.
4. **Defer** optional detail until after the job is done (progressive disclosure); never front-load setup before the first success.
5. **Repeat in one tap:** the thing done last time (the same meal, order, transfer) is offered whole, before the empty form.
6. **Undo over confirm:** perform the reversible action immediately and offer Undo; confirm only the irreversible and the costly.
7. **Fallback always in reach, never a fork up front:** the primary path is the fast one (scan, voice, suggestion, recent item); a quiet manual path stays visible beside it, and takes over with what was already captured when the fast one fails.

## 4. State matrix

For every screen in the flow, decide what each state looks like and what the user can do in it. A blank cell is a bug waiting to ship.

| State | Must show | Must allow |
|---|---|---|
| First use / empty | why it is empty, the one next action | that action, in one tap |
| Loading (<400 ms) | nothing new; keep the old content | — |
| Loading (>400 ms) | skeleton of the real layout, or progress with a reason | leave; Cancel only if it really stops the work |
| Loading (>10 s) | real progress, or an honest line that changes; nothing invented | leave and find the result kept on return |
| Partial | what loaded, what is missing | retry the missing part |
| Error | what happened, in plain words, and the fix | retry, edit, leave without losing input |
| Offline | that it is offline, what still works | keep working; sync later |
| Success | the result in place (the new row, the updated number) | undo, next likely action |
| No permission | why it is needed, what happens without it | continue without it, or open settings |
| Long / extreme content | real worst-case data (see `emil-kowalski/break-ui`) | the same actions, nothing clipped |

**Failure table.** When one action passes through three or more links (device, network, server, an outside service, people, storage, payment), the screens alone hide the gaps. Write one table before the code, one row per link:

| Link | While it works, the person sees | Slow | It fails | The app was closed meanwhile | Charged | Kept |
|---|---|---|---|---|---|---|

- Fill it from the code or the contract, not from hope. A cell nobody checked says «not checked»; a blank one is a bug waiting to ship.
- «It fails» has two cases: a refusal we know, and an answer that never came. In the second the work may be done and paid for: say so, and let a retry recover the same request.
- The table lives in the feature's own document and is the list of tests; keep one, not a copy per team.

## 5. Keep the person oriented and safe

- **Never lose input:** drafts survive dismissal, navigation, backgrounding, errors and reloads.
- **Back is predictable:** it returns to the exact previous place, scroll and input intact; a sheet closes before a screen pops.
- **One name per action:** the button «Save» produces «Saved»; the vocabulary does not change mid-flow.
- **Errors at the field, at the moment:** validate on blur or submit, not on every keystroke; never clear the field.
- **Show progress only when there are steps:** a multi-step flow shows where they are and what remains; a single screen does not get a stepper.
- **Spatial model:** forward slides in from the trailing edge, a sheet rises from where it was invoked, dismissal reverses entry. Motion explains the change; it never delays it (motion craft: `emil-kowalski/animate`, `emil-kowalski/animate-expo`).
- **Feedback within 100 ms** for every tap (pressed state, haptic on native), a result or a progress state within 400 ms.
- **Teach once:** a hint for a hidden gesture appears the first couple of times, then never again; nothing teaches by blocking.

## 6. First run

Sort every first-run question into **enrolment** (required by law or to exist at all), **set-up** (makes the first result better, skippable) or **tour** (moves to the place where it helps). Only enrolment stands before the first useful result, unless the project decides on a short skippable set-up there. Say why a personal fact is needed, next to the field.

## 7. Heuristics to check the result against

- Hick: fewer, clearer choices per screen; group and default the rest.
- Fitts: primary action large and in the thumb zone; destructive action away from it.
- Doherty: responses under 400 ms keep people in flow; otherwise show progress.
- Jakob: use the platform's patterns (iOS sheets, swipe actions, tab bars) before inventing new ones.
- Tesler: complexity that cannot be removed moves to the system, not the user.
- Goal gradient and peak-end: show nearness to done; make the finish feel finished.
- Nielsen's ten, quickly: visibility of status, match the real world, user control (undo), consistency, error prevention, recognition over recall, flexibility (shortcuts for repeat users), minimal design, error recovery, help in context.

## Output

Deliver, in this order: the job lines, the before/after step table with counts (taps, fields, decisions, waits), the state matrix for every screen, the cut list with the reason for each cut, and open questions that only the owner can answer. Then hand over: visuals to `frontend-design` (or `taste-skill` for public pages), motion to `emil-kowalski`, copy to the project's copy skill if one exists, and verify the built flow with `web-design-guidelines` or `frontend-code-review`.

Universal minimums for forms, search, states, charts and honest design: `../floors.md`.

If the project ships its own UX, native-interaction, design-system or copy skill, those rules win over anything here.
