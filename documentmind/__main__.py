import argparse
from PIL import Image
from .extract import extract


def main():
    parser = argparse.ArgumentParser(description="Read a local PDF, PNG or JPEG.")
    parser.add_argument("file")
    args = parser.parse_args()
    try:
        pages = extract(args.file)
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))
    for page in pages:
        print(f"Page {page.number} [{page.method}]")
        print(page.text or "(No readable text found)")
        print()


if __name__ == "__main__":
    main()
