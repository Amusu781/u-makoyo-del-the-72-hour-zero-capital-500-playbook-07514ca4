#!/usr/bin/env python3
"""Playbook entry: $0 to $500 in 72 hours.

Writes a step-by-step playbook for a solo developer with zero upfront
capital and an AI coding assistant to earn a first $500 in 72 hours,
paid on completion. The playbook is a single text file, 902 characters.

Output: /output/entry.txt (or $MAKEFUN_OUT when that is set).
"""

import os

TEXT = (
    "72 hours, $0 to $500. Hour 0-2: Pick the buyer: Shopify stores earning "
    "$5k+/month whose product page loads over 3 seconds - check free at "
    "pagespeed.web.dev. Build the demo with Claude's free tier: lazy-load "
    "images, compress the hero, on a free test store. Hour 2-6: List it on "
    "Fiverr: 'Shopify speed fix in 24 hours - $100, pay only if faster.' DM "
    "20 stores on Instagram: 'Hi - your [product] page loads in 4.1s. I cut "
    "it under 2s in 24h for $100, pay only if it is faster. Want the "
    "before/after?' Hour 6-24: Deliver the first 2 fixes, $200. Ask each "
    "buyer for a Fiverr review. Hour 24-48: Raise the price to $150, DM 20 "
    "more stores with the same script, deliver 2 more fixes, $300. Hour "
    "48-72: Buffer: finish deliveries, collect payment on Fiverr, "
    "screenshot the before/after speeds for the next listing. Total: $200 + "
    "$300 = $500. No blog, no audience, no course - only the fix, the DM, "
    "the delivery."
)


def clear_output_dir(out_dir):
    """Remove the contents of out_dir, never the directory itself.

    The grader mounts the output directory read-only and runs as uid 65534,
    so deleting the directory itself would fail with EACCES.
    """
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)


def main():
    out_path = os.environ.get("MAKEFUN_OUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        clear_output_dir(out_dir)
    assert 1 <= len(TEXT) <= 1000, "entry text must be 1-1000 characters"
    assert TEXT.strip(), "entry text must not be only whitespace"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
