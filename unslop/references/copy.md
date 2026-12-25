# UI-copy tells

Read-only yes/no pass over every user-facing string: buttons, labels, empty and error states, toasts, onboarding, placeholders, accessibility labels, notifications, marketing text. A "yes" is a finding. Each is a question: "did a person choose these words, or did a default fill them?". The project's own copy skill and voice win; this list covers what a linter cannot see.

Exempt on purpose: empty states, errors and destructive confirmations may explain what happens next, because the reader needs it.

## Language-neutral

1. Narrating the UI the reader can already see ("Tap the button below to get started", "This chart shows...").
2. A label that repeats its icon, placeholder, button or section heading.
3. "Not just X, but Y" / "it's not X, it's Y". Say the Y.
4. A slogan fragment or staccato run ("Simple. Fast. Yours.").
5. A feeling named instead of a mechanism or number: seamless, effortless, magic, unlock, supercharge.
6. Leaked design or process notes ("updates in real time", "powered by AI", a long parenthesis about how it works). Say what the reader gets.
7. A chain of facts joined by a dot or pipe that nobody acts on ("12 items · Updated 2m ago · Synced").
8. A forced triad (three items because three sounds complete) or three parallel bullets that say one thing.
9. Chatbot residue or flattery ("Great question!", "Certainly!", "I hope this helps"), including in an assistant's own replies.
10. A hedging stack ("may potentially help"). One hedge where the fact is truly uncertain.
11. An error or empty state without the cause or the next step (a bare "Something went wrong").
12. A vague declarative with no specific ("This matters", "The reasons run deeper").
13. Different words for one thing in nearby strings, or one word for two flows. A button that does not name its action ("OK", "Submit" for a save).
14. Consecutive strings on one skeleton: same opener, length and ending.
15. A bold label plus colon that restates the line.
16. A dated promise with a month and no year.
17. A greeting standing in for a title; an exclamation mark on a routine message.
18. A change figure with no comparison ("+12%" — against what); a default CTA that fits any product ("Get started", "Learn more").
19. Placeholder or sample content shipped as real ("Lorem", "John Doe", "[X]", round invented stats).

## Fix direction

Delete first. Then name the action, the cause, the number, the next step. Keep the product's own vocabulary and one voice across the flow. Sterile output is also a tell: do not flatten warmth the project chose.

## Ukrainian

Use only where the product writes Ukrainian; the project's register («ти» or «ви») decides pronouns.

- English marketing calques: «розкрийте потенціал», «безшовний досвід», «наші рішення», «революціонізуйте».
- Stacked verbal nouns and bureaucratic passive («здійснюється обробка даних»): say who does what.
- Reflexive «Ласкаво просимо», an exclamation mark on a routine line, Title Case carried over from English (Ukrainian UI uses sentence case).
- Pronoun mismatch with the project voice, or stacked politeness («будь ласка, будь ласка, спробуйте»).
- Translated slop: «не просто X, а Y» is the same tell as in English.
- Russisms and wrong spelling: check against the project's table or the current orthography (Правопис-2019), not memory.
- Mixed terms for one thing («норма» and «ціль» for the same goal; «ШІ» and «AI» side by side): pick the project's one.
- No public skill checks Ukrainian; read these by eye or encode them in the project's linter.

## English

- Stock AI vocabulary: delve, crucial, pivotal, landscape, tapestry, "serves as", boasts, "seamlessly".
- Title Case on buttons and headings, a period on a button or label.
- "Welcome back, Alex!" as the page title instead of naming the page.
- Em-dash and colon overuse, and a sentence-final "one-line closer" that restates the paragraph.
- Over-compression is a tell too: dropped articles and telegraphic fragments that read as machine output.
