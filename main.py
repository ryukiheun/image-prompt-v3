import os

TEXT = (
    "A [style, default: photorealistic cinematic] image of [subject] [one clear action] "
    "in [setting], [mood, default: calm and warm] mood, "
    "[lighting, default: soft golden-hour side light with gentle shadows], "
    "a single clear focal point, rule-of-thirds composition with clean negative space, "
    "harmonious natural color palette, fine surface textures, tack-sharp focus on the subject, "
    "simple uncluttered background, no text, no logo, no watermark, "
    "anatomically correct hands, no extra limbs"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
