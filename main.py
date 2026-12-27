import os
from pathlib import Path

LINE = (
    "One star: the pasta water boiled dry, the sauce turned to "
    "varnish, and he called it 'smoky'—sir, I am not a seasoning. "
    "I am a witness."
)


def main() -> None:
    # Gate: UTF-8 text, 1-180 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
