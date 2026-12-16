"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable cold email formula to entry.txt: subject line
variants, a personalized opener template, one clear call to action and
a short follow-up. Gate: UTF-8, 1-1000 characters including the final
newline, not whitespace-only.
"""

import os
from pathlib import Path

ENTRY = """SUBJECT (pick one — all phone-short, no clickbait):
1. {{first_name}} — idea for {{company}}
2. Noticed {{trigger}} at {{company}}
3. {{outcome}} without {{usual_cost}}?
4. How {{peer}} got {{metric}}

Hi {{first_name}},

Saw {{company}} {{trigger: just hired 5 reps / launched X / opened Y}}. That usually means {{pain_point}} bites soon. We help {{team_type}} {{outcome}} without {{usual_cost}} — {{peer}} hit {{metric}} in {{timeframe}}.

Worth a 15-min look {{day}}? Reply "yes" and I'll send two times — or "no" and I won't follow up.

— {{your_name}}, {{product}}

FOLLOW-UP (day 3, same thread):
{{first_name}}, quick bump: want the 2-min teardown of how {{peer}} did it? A yes/no is enough.

FILL-INS (2 min per prospect): trigger = one true, recent fact (hire, launch, funding, expansion). pain_point = the cost that trigger creates. peer/metric = a similar company + one number. No peer yet? Swap in "teams like yours" and drop the metric."""


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "entry must not be whitespace-only"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
