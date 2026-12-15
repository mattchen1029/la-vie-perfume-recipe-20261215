"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

An original beginner blend built only from the public notes, with every
ingredient in grams (0.5 g steps a kitchen scale can weigh), ordered
mixing/maceration steps, and one closing patch-test note. Under the
800-character gate.
"""

import os

ENTRY = """Sweet Iris, an original inspired-by blend (50 g batch, fragrance oils).
Top: blackcurrant 0.5 g, pear 0.5 g. Heart: iris 1 g, jasmine 1 g, orange blossom 0.5 g. Base: praline 1.5 g, vanilla 1 g, patchouli 0.5 g, tonka bean 0.5 g. Perfumer's alcohol 43 g.
1) In a clean glass bottle on a scale, add base oils, then heart, then top; swirl 30 seconds after each layer.
2) Pour in the alcohol slowly, cap, and shake gently for 1 minute until clear.
3) Label with the date. Store sealed in a dark cupboard 14 days, shaking once daily; rest 2 more days, then decant into a spray bottle. Wear from week three, when the praline softens and the iris turns powdery.
Patch test first: spray a little on the inner elbow, wait 24 hours, and do not wear it if the skin reddens or itches."""


def main() -> None:
    """Write the entry, guarding the 1-800 character gate first."""
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars, gate is 1-800"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # The grader reads /output/entry.txt; fall back to a local folder
    # when /output is not writable (e.g. testing on a laptop).
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
