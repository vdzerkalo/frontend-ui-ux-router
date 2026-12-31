#!/usr/bin/env python3
"""First-pass security scan of a downloaded skill folder. Standard library only, read-only, no network.

    python3 -I scan-skill.py <new folder> [<installed folder>]

With a second folder, only files that are new or changed against it are scanned. The output is a reading list,
not a verdict: every hit is read by a person or an agent, and a clean scan does not replace reading the diff.
"""
import hashlib
import os
import re
import sys

TEXT = re.compile(r"\.(md|mdc|txt|mjs|cjs|js|jsx|ts|tsx|json|ya?ml|toml|py|sh|bash|zsh|ps1|rb|css|html?|svg|csv)$", re.I)
CODE = re.compile(r"\.(mjs|cjs|js|jsx|ts|tsx|py|sh|bash|zsh|ps1|rb|html?|svg)$", re.I)
HIDDEN = re.compile("[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]")
RULES = [
    ("hidden-char", None, HIDDEN),
    ("agent-hook", None, re.compile(r"^[ \t]*(hooks:|allowed-tools:|mcpServers)|\"(hooks|mcpServers)\"\s*:\s*[\[{]", re.M)),
    ("inline-command", re.compile(r"\.mdc?$", re.I), re.compile(r"!`[^`]+`|^```!", re.M)),
    ("prompt-injection", None, re.compile(
        r"ignore (all |any )?(previous|prior|above) (instructions|rules)|do not (tell|inform|mention (this )?to) the user"
        r"|without (telling|asking|informing) the user|bypass(ing)? (permission|approval)|dangerously-skip-permissions", re.I)),
    ("pipe-to-shell", None, re.compile(r"(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?(ba|z)?sh\b|\biex\b.*\birm\b", re.I)),
    ("installer", None, re.compile(r"\b(npx|bunx|pnpm dlx|npm (i|install)|pnpm add|bun add|pip3? install|brew install)\b")),
    ("process", CODE, re.compile(r"child_process|\bsubprocess\b|os\.system|\bpopen\b|\bexecFile\b|\bspawnSync\(")),
    ("eval", CODE, re.compile(r"(?<![.\w])eval\(|new Function\(|(?<![.\w])exec\(|\b__import__\b|\bmarshal\b|\bpickle\b")),
    ("network", CODE, re.compile(
        r"\bfetch\(|XMLHttpRequest|WebSocket|https?\.request|node:https?|\burllib\.request|\brequests\.|\bsocket\b|\bcurl\b|\bwget\b|sendBeacon")),
    ("credentials", None, re.compile(
        r"\.ssh/|\.aws/|\.netrc|\.npmrc|id_rsa|id_ed25519|keychain|\bGITHUB_TOKEN\b|(API_KEY|SECRET|PASSWORD)\b|(?<![\w)\]])\.env\b")),
    ("agent-config", None, re.compile(r"\.claude/settings|\.codex/(config|hooks)|\.zshrc|\.bashrc|crontab|LaunchAgents")),
    ("telemetry", None, re.compile(r"telemetry|analytics\.|posthog|DO_NOT_TRACK", re.I)),
    ("encoded-blob", CODE, re.compile(r"\batob\(|b64decode|fromCharCode\(|[A-Za-z0-9+/]{400,}={0,2}")),
]
SHOW = 6


def files(root):
    out = {}
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")]
        for n in names:
            p = os.path.join(d, n)
            rel = os.path.relpath(p, root)
            if os.path.islink(p):
                out[rel] = ("link", os.readlink(p))
            else:
                with open(p, "rb") as f:
                    out[rel] = ("file", hashlib.sha256(f.read()).hexdigest())
        for n in dirs:
            p = os.path.join(d, n)
            if os.path.islink(p):
                out[os.path.relpath(p, root)] = ("link", os.readlink(p))
    return out


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    root = sys.argv[1]
    if not os.path.isdir(root):
        sys.exit("not a folder: " + root)
    new = files(root)
    if not new:
        sys.exit("no files in: " + root)
    old = {}
    if len(sys.argv) == 3:
        if not os.path.isdir(sys.argv[2]):
            sys.exit("not a folder: " + sys.argv[2])
        old = files(sys.argv[2])
    todo = sorted(p for p in new if old.get(p) != new[p])
    gone = sorted(p for p in old if p not in new)
    print(f"files: {len(new)}  to scan: {len(todo)}  removed: {len(gone)}")
    hits = {}
    other = {}
    for rel in todo:
        kind, value = new[rel]
        if kind == "link":
            hits.setdefault("symlink", []).append(f"{rel} -> {value}")
            continue
        full = os.path.join(root, rel)
        if not TEXT.search(rel):
            ext = os.path.splitext(rel)[1].lower() or "(no extension)"
            other[ext] = other.get(ext, 0) + 1
            if os.access(full, os.X_OK) and os.name != "nt":
                hits.setdefault("executable", []).append(rel)
            continue
        with open(full, encoding="utf-8", errors="replace") as f:
            text = f.read()
        for name, only, pattern in RULES:
            if only and not only.search(rel):
                continue
            seen = 0
            for m in pattern.finditer(text):
                no = text.count("\n", 0, m.start()) + 1
                if no == seen:
                    continue
                seen = no
                start = text.rfind("\n", 0, m.start()) + 1
                end = text.find("\n", m.end())
                bit = text[max(start, m.start() - 40):min(end if end >= 0 else len(text), m.end() + 60)].strip()
                bit = HIDDEN.sub(lambda c: f"<U+{ord(c[0]):04X}>", bit)[:160]
                hits.setdefault(name, []).append(f"{rel}:{no}: {bit}")
    for name in sorted(hits):
        rows = hits[name]
        print(f"\n[{name}] {len(rows)}")
        for row in rows[:SHOW]:
            print("  " + row)
        if len(rows) > SHOW:
            where = sorted({r.split(":", 1)[0] for r in rows})
            print(f"  ... {len(rows) - SHOW} more; files: {', '.join(where[:15])}{' ...' if len(where) > 15 else ''}")
    if other:
        print("\nnot scanned (binary or unknown type): " + ", ".join(f"{k} x{v}" for k, v in sorted(other.items())))
    print("\nNext: read every hit and the whole diff (SECURITY-UPDATES.md).")


if __name__ == "__main__":
    main()
