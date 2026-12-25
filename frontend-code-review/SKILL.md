---
name: frontend-code-review
description: "Review frontend code (web or React Native) when the user explicitly asks for a review or audit of a PR, branch, pending changes, files or a pasted diff. Evidence-first: reports verified, reachable defects ranked P0-P3, not style preferences. Do not use for implementation-only requests or backend-only code."
---

# Frontend Code Review

Review the requested scope for concrete defects and for violations of the project's explicit contracts. Report what fails, for whom, and how to fix it. Do not redesign; route visual taste to `frontend-design` or `taste-skill`, and motion craft to `emil-kowalski/review-animations`.

## Evidence first

1. **Resolve the scope.** For a PR or branch, find its real base and head (`git merge-base`); do not assume the tracking branch. Include local edits only when they belong to the requested scope. Give any delegated reviewer the same scope and revisions.
2. **Read the contracts.** The changed code, the module that owns the behavior, and the scoped `AGENTS.md` / `CLAUDE.md` / project skills (design system, copy, native UX). Project rules outrank this skill.
3. **Trace consumers.** When logic is removed or moved, name the behavior it preserved and where it lives now. Check affected public types, call sites, tests and stories when they decide correctness.
4. **Verify every candidate** against actual defaults, guards, reachable states and documented exceptions. A missing prop, class or memo at a call site is not a defect when its owner already supplies it. For a diff review, separate introduced or re-exposed defects from pre-existing ones; a file audit may include both.
5. **Look when the source cannot settle it.** Focus order, layout under long text, keyboard behavior, sheet and popup presence, motion under Reduce Motion: check in the browser or simulator. Mocked DOM tests and type checks alone do not establish them.

## Rule packs

Read only the packs for contracts the change touches, not every topic present in the file:

- Semantics, names, keyboard and focus, forms, overlays, pending/disabled states, responsive or touch interaction: [references/accessibility-ui.md](references/accessibility-ui.md)
- Component ownership, props, state, Effects, navigation, drafts: [references/component-architecture.md](references/component-architecture.md)
- Waterfalls, bundle cost, re-renders, lists, animation cost: [references/performance.md](references/performance.md)
- Types and boundaries, styling and tokens, localized copy: [references/code-quality.md](references/code-quality.md)

For framework, browser or accessibility behavior the project does not settle, consult current official docs or the installed package's types instead of memory.

## Severity and output

- **P0**: immediate harm: widespread breakage, data loss, security or privacy breach.
- **P1**: a reachable failure of a primary flow or public contract; blocks merge.
- **P2**: narrower correctness, accessibility, performance or test defect; a concrete maintenance cost; a material violation of an explicit project rule.
- **P3**: minor actionable cleanup. Omit unless the user asked for a thorough audit.

Choose severity by impact, reachability and recovery, not by topic; accessibility failures are correctness defects. Lead with verified findings, most severe first. Each finding: `path:line`, the triggering scenario or the rule it breaks, and a concrete fix direction. Merge findings with the same cause. List material verification gaps separately; an unverified area is not itself a defect. When nothing survives verification, say so in one line. No praise section, no speculative risks.
