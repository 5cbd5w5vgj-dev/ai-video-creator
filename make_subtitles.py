import sys
from pathlib import Path


def format_timestamp(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    hours, ms = divmod(ms, 3_600_000)
    minutes, ms = divmod(ms, 60_000)
    secs, ms = divmod(ms, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def text_to_srt(text: str, words_per_caption: int = 3, words_per_second: float = 2.8) -> str:
    words = text.split()
    if not words:
        return ""

    blocks = []
    current_time = 0.0
    for i in range(0, len(words), words_per_caption):
        chunk = words[i : i + words_per_caption]
        duration = len(chunk) / words_per_second
        start = format_timestamp(current_time)
        end = format_timestamp(current_time + duration)
        index = (i // words_per_caption) + 1
        blocks.append(f"{index}\n{start} --> {end}\n{' '.join(chunk)}")
        current_time += duration

    return "\n\n".join(blocks) + "\n"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python make_subtitles.py script.txt")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = input_path.with_suffix(".srt")
    srt_content = text_to_srt(input_path.read_text(encoding="utf-8"))
    output_path.write_text(srt_content, encoding="utf-8")
    print(f"Saved captions to {output_path}")
