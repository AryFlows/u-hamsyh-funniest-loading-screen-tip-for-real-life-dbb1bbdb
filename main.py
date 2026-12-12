"""Funniest Loading Screen Tip for Real Life Wins - make.fun entry.

Writes one loading-screen tip for surviving everyday adult life to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os


def loading_screen_tip_for_real_life():
    """The tip itself: second person, fake-helpful, one clean turn."""
    return (
        "Tip: Sleep is your only save point, but your brain "
        "autosaves every worry right before you reach it."
    )


def tip_fits_the_gate(tip):
    """Gate: one sentence, at most 25 words and 160 characters."""
    return len(tip.split()) <= 25 and len(tip) <= 160


def write_tip_to_output():
    tip = loading_screen_tip_for_real_life()
    assert tip_fits_the_gate(tip), "tip must fit the 25-word / 160-char gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(tip)
    print(f"wrote loading screen tip ({len(tip)} chars) to {entry_path}")


if __name__ == "__main__":
    write_tip_to_output()
