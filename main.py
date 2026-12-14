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


# Locking every photographic choice means a seller changes one slot, not the shoot.
def main() -> None:
    assert 1 <= len(ENTRY) <= 780
    assert len(ENTRY.split()) < 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
