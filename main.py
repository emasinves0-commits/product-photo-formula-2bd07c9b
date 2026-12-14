import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [PRODUCT] centered on [SURFACE]; "
    "LIGHTING: large softbox upper-left, white fill card right, soft contact shadow; "
    "BACKGROUND: seamless [COLOR] backdrop, gentle gradient; "
    "CAMERA: 45-degree hero angle, product fills 80% of square frame; "
    "LENS: 85mm, f/8, sharp front-to-back; "
    "STYLE: clean catalog, true-to-life color, crisp label; "
    "AVOID: hands, props, text, reflections, clutter. "
    "EXAMPLE: matte black earbuds case on brushed slate; softbox upper-left, fill right; "
    "seamless warm-grey backdrop; 45-degree hero, 85mm f/8; clean catalog, true color; "
    "no hands, text or clutter."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
