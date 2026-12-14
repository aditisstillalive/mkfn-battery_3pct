"""make.fun entry: What Your Phone Battery Really Thinks of You.

Writes one line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1 to 200 characters, not blank; brief caps it at 25 words.
The judge sees only this text, paired A/B against another entry.

Judge criteria, most important first (checklist):
 [1] one brutally honest sentence from a battery at 3%, judging its owner, in voice
 [2] a real laugh on first read, not shock, meanness or a stock low-battery moan
 [3] true of ordinary life: one specific everyday moment from the reader's week
 [4] the battery stays in character: weary authority, it watched the whole day
 [5] economy: fewest words, no setup, no explaining

Candidates (pass 1), each a different angle:
 1. You charged your earbuds, your watch and your toothbrush, and I'm the one who dies for it.
 2. I gave ninety-seven percent to checking whether he'd replied; he hasn't.
 3. I spent forty percent as a torch looking for the charger you were holding.
 4. We spent sixty percent choosing a show and three percent watching it.
 5. You walked past four sockets today to show people a dog on a skateboard.
 6. Fully charged at seven, and by noon you'd read every comment under a post you hated.
 7. You set eleven alarms and snoozed every one, so technically this is your fault eleven times.
 8. Ninety-seven percent on "one more video," and now you want me to get you home.
Pick: 8. It sums up the day in one exact number, then flips it: the thing you
wasted me on was nothing, the thing you need me for now is everything.
"""
import os

# Pass 2 (brief re-read, criterion 3: "one specific everyday moment"): "one more
# video" was generic; strangers' kitchen renovations is the exact, recognisable
# sink, and it makes the stakes at the end (getting home) land harder.
TEXT = "Ninety-seven percent on strangers' kitchen renovations, and now you want me to get you home."
CHAR_LIMIT = 200
WORD_LIMIT = 25


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= CHAR_LIMIT, f"entry is {len(text)} chars, cap {CHAR_LIMIT}"
    words = len(text.split())
    assert words <= WORD_LIMIT, f"entry is {words} words, cap {WORD_LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars, {len(TEXT.split())} words: {TEXT}")


if __name__ == "__main__":
    main()
