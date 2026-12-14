"""Write the product-photo prompt formula to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA (swap [PRODUCT]): Studio e-commerce hero photo of [PRODUCT], "
    "centered, front to camera; BACKGROUND seamless light-grey sweep, pale "
    "stone plinth; LIGHTING softbox 45° left, white bounce right, faint rim "
    "light; ANGLE three-quarter, 15° above; LENS 85mm, f/8, tack-sharp; "
    "STYLE photorealistic clean premium catalogue, true colour, soft "
    "shadow, square crop, no text/hands/props.\n"
    "EXAMPLE: Studio e-commerce hero photo of an amber glass serum dropper "
    "bottle, centered, front to camera; BACKGROUND seamless light-grey "
    "sweep, pale stone plinth; LIGHTING softbox 45° left, white bounce "
    "right, faint rim light; ANGLE three-quarter, 15° above; LENS 85mm, "
    "f/8, tack-sharp; STYLE photorealistic clean premium catalogue, true "
    "colour, soft shadow, square crop, no text/hands/props."
)


SLOT_LABELS = ("BACKGROUND", "LIGHTING", "ANGLE", "LENS", "STYLE")


def guard_every_slot_twice(text: str) -> None:
    # Template and example must each carry all five decisions, so a
    # half-edited formula fails here instead of shipping lopsided.
    for label in SLOT_LABELS:
        if text.count(label) != 2:
            raise ValueError(f"slot {label} should appear in both halves")


# Locking every photographic choice means a seller changes one slot, not the shoot.
def main() -> None:
    assert 1 <= len(ENTRY) <= 780
    assert len(ENTRY.split()) < 120
    guard_every_slot_twice(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
