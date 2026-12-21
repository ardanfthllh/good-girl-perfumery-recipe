"""Write a Good Girl inspired kitchen-perfumery recipe to entry.txt."""

import os
from pathlib import Path


ENTRY = """Good Girl, Inspired - 30.00g bottle, 15% strength
Use cosmetic fragrance oils/absolutes (not food flavouring) and a 0.01g scale:
Almond 0.60g
Coffee 0.60g
Tuberose 0.75g
Jasmine sambac 0.75g
Tonka bean 0.70g
Cacao 0.50g
Vanilla 0.60g
Fragrance total 4.50g + perfumer's alcohol 25.50g = 30.00g.
Why: almond/coffee first, tuberose/jasmine floral heart, cacao middle, tonka/vanilla sweet warm base.
Mix: gloves on, clean dry glass bottle. Weigh tonka, vanilla and cacao in first, then tuberose and jasmine, then almond and coffee; swirl 1 minute. Add alcohol slowly, cap, shake gently 30 seconds. Label with name/date.
Macerate/cure: store capped in a dark, cool cupboard 4 weeks; shake gently daily in week 1, then weekly. Rest 2 days before first spray; scent softens and blends.
Safety: patch-test 1 drop inside elbow, wait 24 hours; do not use if red, itchy or sore. Avoid eyes/broken skin, flames and children; never drink. Check each oil's supplier skin-safe limit before mixing. Spray lightly."""


def output_dir() -> Path:
    """Pick the grader output folder, falling back to ./output locally."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir
    return Path("./output")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 1000 or "patch-test" not in text:
        raise ValueError(f"entry must be 1-1000 characters with patch-test safety, got {len(text)}")
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
