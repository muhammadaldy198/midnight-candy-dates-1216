"""Write the 2 AM three-ingredient snack recipe to /output/entry.txt."""

import os

ENTRY = (
    "Salted Peanut-Butter Dates (exactly 3): 6 soft Medjool dates (120g), "
    "6 tsp peanut butter (32g), 1/4 tsp flaky salt. Split each date, pull "
    "the pit, spoon in 1 tsp peanut butter, pinch shut. Microwave 20 "
    "seconds until the filling slumps glossy, then scatter the salt. Eat "
    "warm, straight off the plate: caramel chew, molten peanut center, "
    "one salty crackle per bite - a candy bar with no wrapper to tear, "
    "no pan to wash. Dry dates? 10 more "
    "seconds. Runny peanut butter? Chill the filled dates 3 minutes. "
    "Table salt instead? Use half, it hits harder. Still hungry: make 6 "
    "more, the bag is already open."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
