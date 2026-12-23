import re
from collections import Counter
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SAMPLE_PATH = PROJECT_ROOT / "data/raw/sample/HDFS_2k.log"

BLOCK_PATTERN = re.compile(r"\bblk_-?\d+\b")


def inspect_logs():
    levels = Counter()
    components = Counter()
    block_counts = Counter()

    with SAMPLE_PATH.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            parts = line.strip().split(maxsplit=5)

            if len(parts) < 6:
                print(f"Unexpected format at line {line_number}")
                continue

            _date, _time, _pid, level, component, message = parts

            component = component.removesuffix(":")

            levels[level] += 1
            components[component] += 1

            block_ids = set(BLOCK_PATTERN.findall(message))

            block_counts[len(block_ids)] += 1

            if len(block_ids) > 1:
                print(f"Line {line_number} contains {len(block_ids)} distinct blocks")

    print("\nLog levels:")
    print(levels)

    print("\nComponents:")
    print(components)

    print("\nBlock count distribution:")
    print(block_counts)


if __name__ == "__main__":
    inspect_logs()
