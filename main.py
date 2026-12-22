"""Title: 2:13 AM

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. Key's under the fake rock. Put the real rock back on top or the fake
   one blows away. - good dad logic, but needs the locked-out setup.
2. Nice picture of you two. Get me one of just the gate. I want to see
   how they did the hinges. - rare observation, slightly slower landing.
3. Take another video. You keep saying THERE right when it makes the
   noise. - believable, but the kid's mistake carries the joke.
4. Winner below: concern first, then unsolicited stump expertise, and
   the funniest word saved for last.

Revision note: first draft opened "You ok? I'm up."; swapping the order
to "Yeah, I'm up. You OK?" makes it answer the kid before reassuring,
which is how dads actually type at 2 a.m.
"""

import os
from pathlib import Path

ENTRY = "Yeah, I'm up. You OK? Watching a guy on YouTube take a stump out wrong."
LIMIT = 160


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, wrong is doing all the work)")


if __name__ == "__main__":
    main()
