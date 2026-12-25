# Component architecture

Team conventions (module layout, public entrypoints, where state lives) are reviewable contracts. Check the documented exception before reporting a violation, and do not invent a user-facing failure to justify a convention finding.

## Ownership
- Before asking to move state or a handler, trace its consumers and required lifetime. Does a parent coordinate a snapshot, a submission, navigation, shared UI or persistence?
- An extraction must improve ownership or encapsulation; file length alone justifies neither.
- Props and types follow the domain contract and the public API. Private typing style is not a finding.

## State and Effects
- Name the source of truth and the mount / reset boundary. Controlled inputs are not proof that a draft is lifted or persisted.
- An Effect must synchronize with something external. Derived values computed in an Effect, Effects that chain setState, and Effects that respond to events are defects when they cause extra renders, flicker or stale reads.
- Values that depend on the clock, randomness or the network must not be read during render.

## Navigation
- Separate ordinary links from navigation after a mutation, guarded redirects and submit side effects. Back must return the user to where they were, with their input intact.
- Deep links and reloads land on a valid state, not a blank screen.

## Preserve product contracts in refactors
Trace the moved interaction through its real consumer. Expansion, pinned state, swipe actions, keyboard and focus handling, and open-state ownership must survive. The new owner still handles empty, loading, error and missing-optional-data states, and wrappers keep accessible semantics and the controlled-state contract.
