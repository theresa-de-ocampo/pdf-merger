from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from pypdf import PdfWriter
except ImportError:  # pragma: no cover - dependency check
    print(
        "Missing dependency: pypdf. Install it with `python -m pip install -r requirements.txt`.",
        file=sys.stderr,
    )
    raise SystemExit(1)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Merge all PDF files in a folder into a single PDF."
    )
    parser.add_argument(
        "--input",
        default="assets",
        type=Path,
        help="Folder containing the PDF files to merge. Defaults to ./assets",
    )
    parser.add_argument(
        "--output",
        default=Path("output/merged.pdf"),
        type=Path,
        help="Path for the merged PDF. Defaults to ./output/merged.pdf",
    )
    return parser.parse_args()


def find_pdf_files(input_dir: Path, output_file: Path) -> list[Path]:
    if not input_dir.exists():
        raise FileNotFoundError(f"Input directory does not exist: {input_dir}")
    if not input_dir.is_dir():
        raise NotADirectoryError(f"Input path is not a directory: {input_dir}")

    output_resolved = output_file.resolve()
    pdf_files = sorted(
        path
        for path in input_dir.iterdir()
        if path.is_file()
        and path.suffix.lower() == ".pdf"
        and path.resolve() != output_resolved
    )

    if not pdf_files:
        raise FileNotFoundError(f"No PDF files found in {input_dir}")

    return pdf_files


def merge_pdfs(input_dir: Path, output_file: Path) -> Path:
    pdf_files = find_pdf_files(input_dir, output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    writer = PdfWriter()
    for pdf_file in pdf_files:
        writer.append(str(pdf_file))

    with output_file.open("wb") as merged_pdf:
        writer.write(merged_pdf)

    return output_file


def main() -> int:
    args = parse_args()

    try:
        merged_file = merge_pdfs(args.input, args.output)
    except (FileNotFoundError, NotADirectoryError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print(f"Merged PDFs into {merged_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
