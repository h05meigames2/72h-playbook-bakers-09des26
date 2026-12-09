#!/usr/bin/env python3
"""Generate the 72-Hour Zero-Capital $500 Playbook.

Reads the structured plan in plan.json (same directory) and writes:
  - PLAYBOOK.md : the full, followable playbook (human-readable).
  - /output/entry.txt : the judged text, 1-1000 UTF-8 characters.
    The harness runs this program in a sandbox with no network; it uses
    only the standard library and only files shipped in this repository.

Run:  python3 main.py
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_plan():
    with open(os.path.join(HERE, "plan.json"), encoding="utf-8") as f:
        return json.load(f)


def build_entry_text(plan):
    """Assemble the judged playbook text from the structured plan.

    Must stay within the gate: 1-1000 UTF-8 characters. Every step names
    the exact platform, the exact buyer and pain, the exact deliverable,
    the exact price, and the exact outreach script.
    """
    lines = [
        "72-HOUR $500 PLAYBOOK: ONE-PAGE WHATSAPP ORDER PAGES FOR HOME BAKERS.",
        "BUYER: home baker taking orders in messy Instagram DMs, no menu or "
        "prices, losing sales. OFFER: one mobile order page + WhatsApp "
        "catalogue + QR, $125 each, pay on delivery via PayPal/bank. "
        "GOAL: 4 bakers = $500.",
        "HOUR 0-4: build a demo page in HTML on free GitHub Pages for one "
        "real local baker: her 6 best cakes, prices, WhatsApp button.",
        "HOUR 4-8: list 40 home bakers on Instagram (#homebaker + your "
        "city, 1k-10k followers, no site in bio) in a Google Sheet.",
        "HOUR 8-24: DM 20/day: 'Hi [name], I saw your [cake]. Your orders "
        "get lost in DMs. I build a one-page order page with menu + WhatsApp "
        "button for $125, done in 24h, pay only when live. Want a free "
        "preview of yours?'",
        "HOUR 24-48: build for the first 2 yeses, under 3h each with your AI "
        "assistant; collect $125 when live.",
        "HOUR 48-72: build for 2 more, ask each for 2 referrals. "
        "Total 4 x $125 = $500. TOOLS ($0): GitHub Pages, WhatsApp "
        "Business, Canva free, Google Sheets.",
    ]
    return "\n".join(lines)


def render_playbook(plan):
    """Render the full playbook as Markdown from the structured plan."""
    out = []
    out.append("# " + plan["title"])
    out.append("")
    out.append("**Niche:** " + plan["niche"])
    out.append("")
    out.append("**Goal:** " + plan["goal"] + ". **Math:** " + plan["math"] + ".")
    out.append("")
    out.append("## The buyer")
    out.append("")
    out.append("- **Who:** " + plan["buyer"]["who"])
    out.append("- **Pain point:** " + plan["buyer"]["pain"])
    out.append("")
    out.append("## The offer")
    out.append("")
    out.append("- **Deliverable:** " + plan["deliverable"])
    out.append("- **Price:** " + plan["price"])
    out.append("- **Payment:** " + plan["payment"])
    out.append("")
    out.append("## Hour-by-hour plan (72 hours)")
    out.append("")
    for h in plan["hours"]:
        out.append("### " + h["block"] + " — " + h["step"])
        out.append("")
        out.append(h["detail"])
        out.append("")
    out.append("## Exact outreach scripts (copy-paste)")
    out.append("")
    out.append("### First DM (Instagram)")
    out.append("")
    out.append('> "' + plan["dm_script"] + '"')
    out.append("")
    out.append("### Follow-up DM (24 hours later, with preview link)")
    out.append("")
    out.append('> "' + plan["followup_script"] + '"')
    out.append("")
    out.append("### Closing message (page is live)")
    out.append("")
    out.append('> "' + plan["close_script"] + '"')
    out.append("")
    out.append("### If she says she cannot afford it")
    out.append("")
    out.append('> "' + plan["objection"] + '"')
    out.append("")
    out.append("## Free tools (all $0)")
    out.append("")
    for tool in plan["tools_free"]:
        out.append("- " + tool)
    out.append("")
    out.append("## Why it works")
    out.append("")
    out.append(plan["why_it_works"])
    out.append("")
    return "\n".join(out)


def write_output(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    plan = load_plan()

    playbook = render_playbook(plan)

    # The harness reads /output/entry.txt. Locally, fall back to ./output
    # if /output is not writable.
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        out_dir = os.path.join(HERE, "output")

    # PLAYBOOK.md goes to the output directory (writable in the sandbox).
    write_output(os.path.join(out_dir, "PLAYBOOK.md"), playbook)

    # Best-effort copy next to the source for local convenience: the
    # sandbox checkout may be read-only, so a failure here must never
    # abort the run.
    try:
        write_output(os.path.join(HERE, "PLAYBOOK.md"), playbook)
    except OSError:
        pass

    entry = build_entry_text(plan)
    chars = len(entry)
    if not (1 <= chars <= 1000):
        print(f"ERROR: entry.txt is {chars} chars, gate requires 1-1000", file=sys.stderr)
        return 1

    entry_path = os.path.join(out_dir, "entry.txt")
    write_output(entry_path, entry)

    print(f"PLAYBOOK.md: {len(playbook)} chars")
    print(f"entry.txt: {chars} chars -> {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
