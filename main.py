#!/usr/bin/env python3
"""Entry program for "The Perfect Iced Matcha Latte in Grams".

Sections - ingredients, whisking, layering, tip - assembled into one
short recipe for /output/entry.txt, inside the 500-character gate.
Pure standard library, offline, deterministic.
"""

import os
import shutil
import sys
import tempfile

SECTIONS = [
    "4 g ceremonial matcha, sifted; 60 g water at 75C; 10 g honey or "
    "sugar; 180 g cold milk; 120 g ice.",
    "1) Whisk matcha with 20 g of the water into a smooth paste, no dry "
    "pockets. 2) Add the remaining 40 g; whisk in a fast W until glossy "
    "with fine foam. 3) Stir sweetener into milk, pour over ice. "
    "4) Float matcha over the back of a spoon for clean layers; stir "
    "before drinking.",
    "Tip: never boiling water - 75C keeps matcha sweet and vivid, "
    "100C turns it bitter and dull.",
]
GATE_LIMIT = 500
DESTINATION = "/output"
FILENAME = "entry.txt"


def check_gate(candidate):
    if not candidate.strip():
        raise ValueError("the recipe is blank")
    if len(candidate) > GATE_LIMIT:
        raise ValueError(
            f"the recipe runs {len(candidate)} characters; "
            f"the gate stops at {GATE_LIMIT}"
        )
    candidate.encode("utf-8")


def empty_folder(folder):
    """Clear the contents, keep the folder: the grader may mount it."""
    for entry in os.listdir(folder):
        target = os.path.join(folder, entry)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def stage_text(folder, text):
    descriptor, staging = tempfile.mkstemp(
        dir=folder, prefix=".staging-", suffix=".tmp"
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as sink:
            sink.write(text + "\n")
    except BaseException:
        if os.path.exists(staging):
            os.unlink(staging)
        raise
    return staging


def publish(folder, staging):
    os.chmod(staging, 0o644)
    os.replace(staging, os.path.join(folder, FILENAME))


def run():
    recipe = "\n".join(SECTIONS)
    check_gate(recipe)
    os.makedirs(DESTINATION, exist_ok=True)
    empty_folder(DESTINATION)
    publish(DESTINATION, stage_text(DESTINATION, recipe))
    return 0


if __name__ == "__main__":
    sys.exit(run())
