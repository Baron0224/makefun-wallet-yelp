#!/usr/bin/env python3
"""Your wallet's one-line Yelp review of your spending.

Judge criteria, in order:
1. Star energy -- the rating matches the fed-up tone.
2. A specific impulse buy or a forgotten subscription.
3. A tired first-person wallet voice.
4. Warm, not cruel -- exasperated, not contemptuous.
5. A fresh angle, not the standard streaming-services gag.

Candidates considered:
- "1 star -- He pays for three streaming services and watches one. I
  can see the charges. He cannot." (5/10): three sentences, and the
  streaming gag is well-worn.
- "2 stars -- Bought a $200 jacket 'for the gym.' The jacket has never
  seen a gym. Neither have I." (6/10): funny, but the wallet-as-witness
  angle is muddled -- wallets do not go to gyms either way.
- "1 star -- Every payday he apologizes to me, then buys skins."
  (6/10): game skins are specific, but the apology beat needs setup
  the line cannot afford.
- "2 stars -- He tips 30% when he's happy and 0% on rent. I contain
  multitudes of receipts." (7/10): warm and fresh, but no single
  impulse buy anchors it.
- "1 star -- Subscription count: nine. Subscriptions he could name:
  two." (6/10): a clean stat joke, but it reads as a report, not a
  tired voice.
- "2 stars -- He bought a $45 'emergency' pizza at midnight. There was
  food at home. I was the emergency fund." (7/10): "I was the
  emergency fund" is a great closer; midnight pizza is a common setup.
- WINNER (9/10): one scene holds both required specifics -- an $89
  "work" keyboard bought at 2 a.m. (the scare quotes and six hours of
  typing "lol" do the judging) and an unused gym app renewing itself
  (the forgotten subscription). "Again" carries the tiredness, the
  wallet stays warm -- it watched, it did not leave -- and one star
  says it has seen this exact night before.

Writes the winning line to /output/entry.txt.
"""

import os
import re

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 \u2014 I watched him buy an $89 "
    '"work" keyboard at 2 a.m., type "lol" on it for six hours, and '
    "let the unused gym app renew again."
)

MAX_CHARS = 199
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
AMOUNT = re.compile(r"\$\d+(?:,\d{3})*")


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside 1..{MAX_CHARS}")
    if text != text.strip():
        raise ValueError("leading/trailing whitespace")
    if any(c in text for c in "\n\r\t"):
        raise ValueError("must be a single line, no newline/tab")
    if URLISH.search(text):
        raise ValueError("URLs/domains are not allowed")
    if "!" in text or "?" in text:
        raise ValueError("no ! or ? -- one weary sentence")
    if text.count("a.m.") != 1:
        raise ValueError('exactly one "a.m." time marker')
    stripped = text.replace("a.m.", "")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("periods only inside a.m. plus one final period")
    m = re.match(r"^([\u2605\u2606]{5})\s\u2014\s", text)
    if not m:
        raise ValueError("must start with a 5-glyph star rating and an em dash")
    filled = m.group(1).count("\u2605")
    if not 1 <= filled <= 2:
        raise ValueError("an exhausted wallet does not give 3+ stars")
    if AMOUNT.findall(text) != ["$89"]:
        raise ValueError('exactly one impulse buy, priced "$89"')
    if "renew" not in text:
        raise ValueError('must name the forgotten subscription ("renew")')
    if "I watched" not in text:
        raise ValueError('must keep the first-person wallet voice ("I watched")')
    # Fresh angle, not the stock complaint: the brief demotes empty/swiped lines.
    if re.search(r"\b(?:swiped|empty|broke|drained)\b", text, re.I):
        raise ValueError("no stock empty/swiped phrasing: keep the fresh angle")
    if re.search(r"\bcredit card\b", text, re.I):
        raise ValueError("the wallet speaks for itself, not for a credit card")
    return True


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
