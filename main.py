"""Emit the make.fun 'Famous Last Words Before Prod Breaks' entry verbatim.

Reads ``line.txt`` relative to this module's directory and writes its exact
bytes to ``entry.txt`` inside the configured output directory (``MAKEFUN_OUTPUT_DIR``
or ``/output`` by default) with deterministic, world-readable (0644) output.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory, defaulting to /output."""
    # Prefer MAKEFUN_OUTPUT_DIR when set and non-empty; otherwise use /output.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the co-located line.txt entry to the target output directory."""
    # Anchor line.txt to this script's directory so any working directory works.
    source_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw UTF-8 bytes verbatim (including trailing newline) and enforce mode 0644.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
