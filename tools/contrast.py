#!/usr/bin/env python3
"""Check text contrast in Orca app theme JSON files.

Usage: python3 tools/contrast.py THEME.json [THEME.json ...]  (app or terminal theme files)
Exits non-zero if any pair is below its minimum ratio (WCAG relative luminance).
"""
import json
import sys

MIN_TEXT = 4.5
MIN_COMMENT = 3.0  # comments are muted on purpose

PAIRS = [
    ("--foreground", "--background"),
    ("--card-foreground", "--card"),
    ("--popover-foreground", "--popover"),
    ("--muted-foreground", "--muted"),
    ("--primary-foreground", "--primary"),
    ("--accent-foreground", "--accent"),
    ("--sidebar-foreground", "--sidebar"),
    ("--sidebar-accent-foreground", "--sidebar-accent"),
    ("--tab-active-foreground", "--tab-active"),
    ("--tab-inactive-foreground", "--tab-inactive"),
    ("--host-badge-foreground", "--host-badge"),
    ("--chat-inline-code-foreground", "--chat-inline-code"),
    ("--text-link", "--background"),
]


def rgb(hex_color):
    h = hex_color.lstrip("#")[:6]
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def luminance(hex_color):
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb(hex_color)]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


MIN_TERMINAL = 3.0  # ANSI colors; black is exempt (conventionally matches the background)


def check_terminal(path, theme):
    term = theme["terminal"]
    bg = term["background"]
    failures = []
    print(path)
    for key, color in term.items():
        if key in ("background", "black"):
            continue
        r = ratio(color, bg)
        ok = r >= MIN_TERMINAL
        print(f"  {'ok ' if ok else 'BAD'} {r:5.2f} (min {MIN_TERMINAL}) terminal {key}: {color} on {bg}")
        if not ok:
            failures.append(f"terminal {key}")
    return failures


def check(path):
    theme = json.load(open(path))
    if "terminal" in theme:
        return check_terminal(path, theme)
    tokens = theme["tokens"]
    bg = tokens["--background"]
    failures = []

    def test(label, fg, back, minimum):
        r = ratio(fg, back)
        ok = r >= minimum
        print(f"  {'ok ' if ok else 'BAD'} {r:5.2f} (min {minimum}) {label}: {fg} on {back}")
        if not ok:
            failures.append(label)

    print(path)
    for fg_key, bg_key in PAIRS:
        if fg_key in tokens and bg_key in tokens:
            test(f"{fg_key} on {bg_key}", tokens[fg_key], tokens[bg_key], MIN_TEXT)
    for rule in theme.get("tokenColors", []):
        fg = rule.get("settings", {}).get("foreground")
        if not fg:
            continue
        scope = rule["scope"] if isinstance(rule["scope"], str) else ",".join(rule["scope"])
        minimum = MIN_COMMENT if scope.startswith("comment") else MIN_TEXT
        test(f"syntax {scope}", fg, bg, minimum)
    if "--border" in tokens and "--card" in tokens:
        print(f"  info {ratio(tokens['--border'], tokens['--card']):5.2f} --border on --card")
    return failures


def main(paths):
    assert paths, "usage: contrast.py THEME.json [...]"
    failures = [f"{p}: {label}" for p in paths for label in check(p)]
    if failures:
        print("\nFAILED:\n  " + "\n  ".join(failures))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
