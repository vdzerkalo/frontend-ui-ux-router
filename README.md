# Frontend UI/UX Router

One agent skill that picks the right design skill for the job. You ask for a screen, a flow, an animation, an audit or a review; the router loads one matching skill out of about 40 instead of all of them, and keeps every one of them inside your project's own design rules.

It works for any project, web or native. It has no brand, tokens or project paths of its own: if your project has a design system or design skill, that wins.

[Українською](README.uk.md)

## What is inside

| Folder | Job |
|---|---|
| `SKILL.md` | The router: which skill for which request, and in what order |
| `floors.md` | Minimums for every UI: targets, input, states, motion, charts, accessibility, honest design |
| `agent-brief.md` | What to give a subagent or an outside reviewer |
| `SECURITY-UPDATES.md`, `scripts/scan-skill.py` | How to update the inner skills: security review first |
| `user-flow`, `unslop` | Flows and states; finding template-looking UI and robotic text (English, Ukrainian) |
| `frontend-design`, `ui-ux-pro-max` | Building UI; searchable palettes, fonts, UX rules, stack notes |
| `emil-kowalski`, `jakubkrehel` | Motion and interaction craft; ranked interface audits, checks at every width |
| `web-design-guidelines`, `frontend-code-review` | Rule-list audit; code review |
| `taste-skill` | Public pages. Not in the repo (about 122 MB): fetched by a script at a pinned commit |

Most of it is Markdown. Python 3 is needed for the `ui-ux-pro-max` search, Node 22+ and Chrome or Edge for `taste-skill`.

## Install

Read what you install: a skill is text your agent obeys. Then clone it once into the shared folder:

```sh
git clone https://github.com/vdzerkalo/frontend-ui-ux-router.git ~/.agents/skills/frontend-ui-ux-router
```

Optional, for landing pages and other public pages:

```sh
~/.agents/skills/frontend-ui-ux-router/scripts/fetch-taste-skill.sh
```

Then connect your agent (documentation checked on 2026-12-25):

| Agent | Reads `~/.agents/skills` | What to do | Call it with |
|---|---|---|---|
| **Claude Code** | **No** (its docs list only `.claude/skills`) | make the link below | `/frontend-ui-ux-router` |
| **Codex** | Yes | nothing | `$frontend-ui-ux-router` |
| **Antigravity** | Yes | nothing | name the skill in the request |
| **Gemini CLI** | Yes | nothing | name the skill in the request |
| **Cursor, Grok Build** | Yes, per their docs | nothing; they may also list the inner skills one by one | name the skill in the request |

Claude Code, macOS and Linux:

```sh
mkdir -p ~/.claude/skills
ln -s ~/.agents/skills/frontend-ui-ux-router ~/.claude/skills/frontend-ui-ux-router
```

Claude Code, Windows (Command Prompt):

```bat
mkdir "%USERPROFILE%\.claude\skills"
mklink /J "%USERPROFILE%\.claude\skills\frontend-ui-ux-router" "%USERPROFILE%\.agents\skills\frontend-ui-ux-router"
```

**One project only:** put the folder in `<project>/.agents/skills/` and, for Claude Code, run this in the project root:

```sh
mkdir -p .claude/skills
ln -s ../../.agents/skills/frontend-ui-ux-router .claude/skills/frontend-ui-ux-router
```

Start a new agent session afterwards.

## Automatic loading is off by default

The router is meant to be called by name, so it does not take over small frontend edits or fill the context.

| Agent | Off (as shipped) | Turn it on |
|---|---|---|
| Claude Code | `disable-model-invocation: true` in `SKILL.md` | delete that line |
| Codex | `allow_implicit_invocation: false` in `agents/openai.yaml` | set it to `true` |
| Cursor, Grok Build | the same `SKILL.md` line, per their docs | delete that line |
| Gemini CLI | no such switch; it asks before activating a skill. `/skills disable frontend-ui-ux-router` turns it off fully | `/skills enable frontend-ui-ux-router` |
| Antigravity | no documented switch: it may pick the skill by its description. Keep the folder out of `~/.agents/skills` and in one project if you do not want that | on already |

## Use

```text
/frontend-ui-ux-router audit the checkout on a phone
/frontend-ui-ux-router people get lost in onboarding, fix the flow
/frontend-ui-ux-router this page looks AI-made
/frontend-ui-ux-router check the app at every width
```

## Update

The repo itself, looking before merging:

```sh
cd ~/.agents/skills/frontend-ui-ux-router
git fetch
git diff HEAD origin/main
git merge --ff-only origin/main
```

To move an inner skill to a newer upstream version, ask your agent: "update the inner skills of frontend-ui-ux-router". It must follow [`SECURITY-UPDATES.md`](SECURITY-UPDATES.md): pinned commit, scan, full diff, and only then the copy. Reviewed commits are listed in [`UPSTREAMS.md`](UPSTREAMS.md). The review lowers the risk; it is not a guarantee.

## Licence

The router and the parts written here are MIT ([`LICENSE`](LICENSE)). The inner skills belong to their authors and keep their own licences: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). This project is not affiliated with those authors or with any agent vendor.
