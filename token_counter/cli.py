"""Command-line interface for token-counter."""

import argparse
import sys

from .counter import count_tokens


def main() -> int:
    parser = argparse.ArgumentParser(description="Count tokens using tiktoken.")
    parser.add_argument("text", nargs="+", help="Text to count")
    parser.add_argument(
        "--model",
        default="cl100k_base",
        help="tiktoken model or encoding name (default: cl100k_base)",
    )
    args = parser.parse_args()

    try:
        print(count_tokens(" ".join(args.text), args.model))
    except (TypeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())