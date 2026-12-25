# Accessibility and interaction

Broken keyboard access, missing accessible names, lost focus and unreachable content are correctness defects. Judge the rendered behavior and the user's flow, including what the primitive already supplies.

## Semantics and names
- Does the final element keep the intended role (button, link, field, heading) and its keyboard behavior? Check the primitive's composition before judging the rendered tag.
- Do controls, meaningful images and icon-only actions have a usable name (`aria-label`, `accessibilityLabel`)? Is decorative content hidden from the tree?
- When labels, help or error text change, check the computed name and description in every affected state, including content that unmounts.
- Page structure: heading levels, landmarks, and the semantic locators tests rely on.

## Keyboard, focus and async transitions
- Can the changed control be reached, operated and left by keyboard (web) or by VoiceOver swipe order (native)?
- Is the focused element visibly indicated? Fix the owning component, not each call site.
- Does focus stay useful through pending, success, failure, dismissal and retry? Where does it return when a sheet closes or a row is deleted?
- Are unavailable actions blocked on every input path (pointer, keyboard, touch, assistive tech), and can the user tell why they cannot proceed?
- Loading states keep the control's name; status changes that matter are announced, not every one.

## Forms
- The right element owns submission, including Enter / return-key submit.
- Values participate in validation with the right name, type and disabled / read-only behavior; numeric input uses the correct keyboard and parser.
- Paste, autofill and the platform keyboard work for the field's purpose.
- Errors sit next to their field, appear at the right moment, move focus to the first invalid field, and clear when fixed. Typed input survives an error or a dismissal (drafts).

## Overlays and reachability
- Essential content is never hover-only; touch and screen-reader users reach it too.
- Triggers keep their name while closed; the open popup or sheet has a name.
- Open / close keeps the intended focus, dismissal and draft lifetime.

## Visual and runtime evidence
For changed layouts, check long and localized text, the smallest supported viewport, browser zoom or Dynamic Type at its largest size, forced colors, and safe areas. For changed motion, check Reduce Motion and that interaction stays usable mid-animation. Report the demonstrated failure, not the absence of a preferred utility class.
