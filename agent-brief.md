# Brief for a subagent or an outside reviewer

Read when you hand UI work or a review to another agent. It sees only what you give it: fill in every line, or write "unknown".

## Builder

1. **Goal**: the owner's own words, then the one outcome the person using the screen needs.
2. **Surface**: screen or route, platform, sizes, themes, languages.
3. **Read first**: absolute paths to one sibling `SKILL.md`, `floors.md`, the project's design skill and the files to change. Not the router.
4. **Values**: colours, spacing, type and motion by the project's token names. If a token is missing, report the gap; do not invent one.
5. **States**: which of loading, empty, error, populated, edge and offline apply, and what each shows.
6. **Scope**: what may change, what must stay (behaviour, routes, test ids, labels), no new dependency.
7. **Done means**: the evidence to bring back, such as screenshots at named sizes and themes, and the checks that passed.

## Reviewer

Begin with "READ-ONLY: change no file, run nothing that writes." Then give:

1. The exact commit, diff or build under review, and how to see it rendered.
2. The rules: real copies of the skills and project docs. A sandboxed agent may not follow a symlink or see your home folder.
3. What is decided on purpose, so that it is not reported again. Do not give your own verdict.
4. The answer format: severity, `file:line` or screen and size, what the person experiences, the rule with its source, the smallest fix.
5. "List what you did not cover." Silence about an area is not a pass.

Check each finding against the code before acting on it. A reviewer's rule with no source is an opinion.
