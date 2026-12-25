# Code quality

Use this pack for changed type, styling or copy contracts. General style preferences are not findings.

## Types and boundaries
- Name the type information lost by a widened field, a mirrored DTO or an assertion, and trace its consumers before proposing an adapter.
- Moved imports still go through the intended public boundary.
- New aliases and forwarding layers need a real migration or compatibility reason.

## Styling and tokens
- Colors, spacing, radii, type sizes and motion values come from the project's tokens or theme. A raw value that duplicates or bypasses a token is a finding when the project has the token.
- Dark mode, state colors (pressed, selected, disabled, error) and focus styling are owned by the component, not patched per call site.
- Report the violated contract or the rendered failure, not the absence of a favorite utility class.

## Copy
- Every user-facing string goes through the project's i18n; keys stay in their feature namespace and stay in sync across locales; interpolation matches its consumer.
- Action and recovery copy names the real next step, and an action keeps one name through the flow (button «Save» → toast «Saved»). A wording preference alone is not a defect; show ambiguity or a broken project rule.
