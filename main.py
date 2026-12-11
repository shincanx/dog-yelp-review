import os

REVIEW = (
    "4 stars. He locks the bathroom door like I haven't seen worse. "
    "At 3 a.m. he sits on the kitchen floor, splits one banana, "
    "tells me everything. Ambience: haunted. Staff: mine."
)


def main():
    # One exact household detail (the 3 a.m. banana) carries the review;
    # the rating and the ambience/staff verdict wear the Yelp shape.
    line = REVIEW.strip()
    assert 1 <= len(line) <= 199
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
