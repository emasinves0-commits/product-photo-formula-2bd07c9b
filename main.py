import os

ENTRY = (
    "FORMULA: [PRODUCT] on [SURFACE]; "
    "LIGHTING: dual softboxes at 45° (5600K), key left, fill right at half power; "
    "BACKGROUND: seamless [COLOR] cyclorama; "
    "CAMERA: 45-degree hero angle, product fills 80% of frame; "
    "LENS: 85mm macro, f/8, sharp front-to-back; "
    "STYLE: clean e-commerce catalog, true-to-life color, soft contact shadow, square 1:1 crop; "
    "AVOID: hands, props, added text, glare, blur, distortion. "
    "EXAMPLE: amber glass serum bottle on polished white marble; "
    "dual softboxes at 45° (5600K), key left, fill right half power; "
    "seamless cream cyclorama; 45-degree hero, bottle fills 80%; 85mm macro f/8; "
    "clean catalog, true amber color, soft contact shadow, 1:1; "
    "no hands, props, added text, glare or blur."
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
