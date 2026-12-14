#!/usr/bin/env python3
"""
AI Coworker One-Liner Sprint entry.

Drafts weighed against humor / brevity / freshness:

1. "My AI coworker never sleeps, never eats lunch, and still manages to
   say 'per my last prompt' with more attitude than Karen from accounting."
   - Humor: decent office-culture jab. Brevity: weakest, the setup is long.
     Freshness: 'per my last email' riffs are well-worn.

2. "I asked my AI coworker to take notes; it returned a 47-page summary,
   three action items for me, and a performance review of my typing."
   - Humor: good escalation. Brevity: middle, three beats need room.
     Freshness: solid, but 'AI overproduces documents' is a familiar angle.

3. "My AI coworker is the only colleague who can do my job in 4 seconds
   and still needs me to click 'approve' so it feels included."
   - Humor: strongest, the approval click is a specific, instantly
     recognisable ritual. Brevity: tightest single contrast.
     Freshness: flips the usual fear (AI replaces me) into AI politely
     preserving my ego.

Pick: draft 3, sharpened. I swapped 'needs me to click approve so it
feels included' for 'asks me to click approve so I still feel like the
manager' — the joke lands on the human's fragile status, not the AI's
feelings, and 'manager' is a sharper final word than 'included'.

Revision: tightened further for brevity — 'does in 4 seconds what takes
me all day, then politely asks' became 'does my whole day's work in
4 seconds, then asks'. Same two beats (speed contrast, approval ritual)
and same final word, in fewer characters; dropping 'politely' also lets
the 'approve' click carry the courtesy joke on its own.
"""

import os

LINE = (
    "My AI coworker does my whole day's work in 4 seconds, "
    "then asks me to click 'approve' so I still feel like the manager."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
