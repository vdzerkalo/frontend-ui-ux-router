# Performance

Report a reachable cost with a causal path: request ordering, bundle output, repeated expensive work, or rendering evidence. A missing optimization alone is not a finding.

- **Waterfalls:** show that the requests are independent and on the user-visible critical path. Keep execution conditions and error ownership when proposing parallel fetches or streaming.
- **Eager imports:** name the module's cost and when the feature needs it. Check real bundler output before calling a barrel import or a dynamic path a regression.
- **Server work:** find duplicated requests or oversized serialized data, and the request-local owner that can deduplicate them.
- **Re-renders and subscriptions:** trace the changing value to the affected consumer before proposing narrower state, selectors or memoization.
- **Reference identity:** query libraries usually hash keys by value, so recreating an equal key is not a new query. Require a stable reference only for a consumer whose behavior or cost depends on it (memoized child, Effect dependency, library API). Never use memoization to hide an ownership or dependency bug.
- **Lists, layout, motion:** establish the supported data size or interaction and its rendering cost. Do not demand virtualization, caching or an animation rewrite just because an API or CSS property appears. Animation cost specifics: `emil-kowalski/animation-performance`.
- **Native:** JS-thread work during gestures or transitions, images decoded at full size, and layout recalculation on every keystroke are the usual measurable costs.
