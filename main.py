"""Funniest one-line excuse for a 400-line config that prints hello world.

First draft was the enterprise list (feature flag, environments, schema
version, rollback to "hello") -- sharp, but that is the family hundreds
of entries will use. The locked line below is the inherited-config fear
every developer recognises: one specific line once took down payments,
so nobody dares prove the greeting is not structural.
"""

import os

LINE = (
    "I kept the 400-line config because line 237 once took down "
    "payments, and no one can prove 'hello world' isn't load-bearing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 300, f"entry is {len(LINE)} chars, cap is 300"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
