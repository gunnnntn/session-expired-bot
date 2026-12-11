#!/usr/bin/env python3
"""One-line rewrite of "your session has expired, please log in again".

Judge criteria, in order (L-024: first criterion before funny):
1. Rewrite the expired-session/login notice as one line <=199 chars that is
   funny AND painful; other subjects lose.
2. The joke lands in the final words; the setup must not leak the punchline.
3. A fresh take other lines won't reach; no stock computer-help gag.
4. Every character earns its place: no padding, no restating the notice,
   no explaining the joke.
5. A sting for anyone who lost work to a login screen: laugh + wince.

Lessons applied: L-015 (avoid the first cliche everyone writes, duplicate
risk) and L-044 (one concrete specific scene + one punchline).

Brainstormed candidates and verdicts:
1. "Your session expired, taking your unsaved form, your train of thought,
   and the password you were about to remember with it."
   REJECT: list-of-three is the obvious shape (L-015) and "with it" is a
   dead final beat; the joke ends before the line does.
2. "For your security, we logged you out mid-sentence, deleted the
   sentence, and will now quiz you on a password from 2019."
   STRONG but REJECT: "for your security" + old-password quiz is a
   well-worn angle other entrants will reach; two stings compete.
3. "Session expired. Good news: we saved your username. Bad news: that was
   the only part you didn't need saved."
   REJECT: good/bad-news frame is stock, and it never shows the lost work,
   so the wince (criterion 5) is weaker than the laugh.
4. "Your session has expired, which is computer for: your work is gone,
   your password is wrong, and somehow this is for your protection."
   REJECT: "which is computer for" is a borrowed stock gag (criterion 3)
   and it explains the notice instead of replacing it (criterion 4).
5. "Please log in again: your unsaved essay has been promoted to a memory,
   and the password field is now your only witness."
   REJECT: pretty, but "only witness" is abstract; no concrete scene a
   reader has actually lived (L-044), so recognition is low.
6. "Your session expired at the exact moment you trusted the autosave icon."
   REJECT: sharp but underweight at ~72 chars; one beat, no scene, and the
   autosave-trust angle is a first-thought cliche (L-015).
7. "We kept you logged in through three ads and a survey, then expired your
   session one click before Submit."
   CLOSE: concrete and painful, but "we kept you logged in" spends
   characters on the site's voice and the lost work is only implied.
8. "Funny how your session survived three ads, a survey, and a cookie
   banner, but expired one click before Submit."
   CLOSE: "Funny how" is padding that announces the joke (criterion 4);
   dropping it tightens every remaining character.
9. "Your session survived the ads, the survey, and both cookie banners,
   then expired with your finished form one click before Submit."
   CHOSEN: one lived scene (the session happily survives every annoyance
   the site profits from) and one punchline in the final word, "Submit" --
   the exact click the expiry stole. "Both cookie banners" is the specific
   detail that makes it recognition, not a generic gag; "finished form"
   names the lost work without restating the notice or explaining anything.
   Fresh angle: the session's loyalty was to the ads, not to you.
"""

from pathlib import Path

LINE = (
    "Your session survived the ads, the survey, and both cookie banners, "
    "then expired with your finished form one click before Submit."
)
MAX_CHARS = 199
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE == LINE.strip() and "  " not in LINE, "no stray whitespace padding"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, max {MAX_CHARS}"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    written = OUTPUT.read_text(encoding="utf-8")
    assert written == LINE + "\n", "read-back mismatch"
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
