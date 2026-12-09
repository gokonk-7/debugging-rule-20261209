#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun bounty entry.

Assembles the rule from its named trap and its concrete move, validates it
(one sentence, 1-200 chars, UTF-8), and writes it to /output/entry.txt
(and ./output/entry.txt for local verification).
"""

# The trap: prod silently runs an older build than the one you just fixed.
TRAP = "Your fix works locally but not in prod because prod runs an older build"

# The move: prove which build is actually running before debugging the code.
MOVE = "log the git hash at startup and compare it to the deployed one before you debug a line of code"

RULE = f"{TRAP}: {MOVE}."


def validate(rule: str) -> None:
    assert isinstance(rule, str)
    assert rule.strip() == rule, "rule must not have leading/trailing whitespace"
    assert 1 <= len(rule) <= 200, f"rule must be 1-200 chars, got {len(rule)}"
    assert rule.count(".") == 1 and rule.endswith("."), "rule must be exactly one sentence"
    assert "\n" not in rule, "rule must be a single line"
    rule.encode("utf-8")


def main() -> None:
    validate(RULE)
    import os

    for out_dir in ("/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")):
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(RULE)
    print(RULE)
    print(f"characters: {len(RULE)}")


if __name__ == "__main__":
    main()
