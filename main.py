"""Write the one-line Python competition entry."""

from argparse import ArgumentParser
from pathlib import Path


ENTRY = (
    "from functools import reduce; jobs=[23,19,17,13,11,7]; total=sum(jobs); "
    "best=(reduce(lambda bits,t:bits|bits<<t,jobs,1)"
    "&((1<<(total//2+1))-1)).bit_length()-1; "
    'print("Optimal workloads:",best,total-best)'
)


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("/output"),
        help="directory to receive entry.txt (default: /output)",
    )
    output_dir = parser.parse_args().output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
