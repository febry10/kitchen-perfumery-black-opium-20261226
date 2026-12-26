#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe.

Writes one short original DIY perfume recipe to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).

Pure stdlib, deterministic, no network. The recipe is written fresh
here from the publicly known notes of Black Opium; it is not a copy
of any proprietary formula.
"""

import os
import sys

os.umask(0o022)

RECIPE = (
    "Midnight Coffee Gourmand - inspired by Black Opium (30 ml)\n"
    "\n"
    "Blend, in grams: black coffee absolute 1.6, vanilla absolute 1.4, "
    "jasmine absolute 0.9, orange blossom absolute 0.7, pear fragrance "
    "oil 0.8, pink pepper CO2 0.4, patchouli oil 0.8, cedarwood oil 0.9. "
    "Add perfumer's alcohol 22.5.\n"
    "\n"
    "Method: weigh the oils into a 30 ml amber glass bottle, add the "
    "alcohol, cap and shake for 30 seconds. Coffee leads and vanilla "
    "rounds it, so the blend stays dark and bitter - a deep gourmand, "
    "never sweet, never a cafe latte.\n"
    "\n"
    "Macerate 4 weeks in a cool, dark place, shaking once a week. "
    "Chill 48 hours, filter through coffee filter paper, then cure "
    "1 week in the bottle before wearing.\n"
    "\n"
    "Patch test: dab one drop on the inner forearm and wait 24 hours. "
    "If redness or itching appears, dilute further or do not use. "
    "Keep away from eyes and broken skin."
)


def output_path():
    """Resolve the output file: the harness dir first, local fallback."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(os.path.join(os.getcwd(), "entry.txt"))
    for path in candidates:
        directory = os.path.dirname(path)
        try:
            os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(RECIPE)
            os.chmod(path, 0o644)
            return path
        except OSError:
            continue
    return None


def main():
    text = RECIPE
    # Gate: UTF-8 text, 1 to 1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of range"
    assert text.strip(), "recipe is only whitespace"
    text.encode("utf-8")

    path = output_path()
    if path is None:
        print("error: could not write entry.txt anywhere", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
