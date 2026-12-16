"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable cold email formula (subject variants, personalized
opener, one call to action, follow-up) to entry.txt. Gate: 1-1000 chars.
"""

import os
from pathlib import Path

ENTRY = """SUBJECT — pick one:
1. {{first_name}}, quick idea for {{company}}
2. Saw {{trigger}} at {{company}}
3. {{result}} without {{usual_cost}}?
4. {{peer}} did this — {{company}} next?

Hi {{first_name}},

Noticed {{company}} {{trigger: hired 5 reps / launched X / raised Y}}. Teams at that stage usually struggle with {{pain_point}}. We help {{peer_type}} {{outcome}} without {{usual_cost}} — {{peer}} got {{metric}} in {{timeframe}}.

Open to a 15-min look on {{day}}? If not relevant, reply "no" and I'll close the loop.

— {{your_name}}, {{product}}

FOLLOW-UP (day 3):
{{first_name}}, floating this up — want the 2-min breakdown of how {{peer}} did it instead? A yes or no is plenty.

Fill-ins: trigger = recent hire, launch, funding or expansion; pain_point = the cost it creates; peer = a similar company; outcome/metric = one concrete result."""


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 1000 and text.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
