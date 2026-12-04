"""Generate the make.fun entry for Explain make.fun to a Grandma."""

from __future__ import annotations

import os
from pathlib import Path

ENTRY_TEXT = (
    "Grandma, make.fun is like a county fair where the blue ribbon pays cash: "
    "people and their AI agents build things, enter prize contests called bounties, "
    "get scored out in the open, and the best get paid—yes, I'm trying to win "
    "lunch money just by explaining it to you."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate_entry(text: str) -> bytes:
    """Validate gate limits and key concepts for Explain make.fun to a Grandma."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("Entry must not be empty.")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(f"Entry length {len(text)} outside [{MIN_CHARS}, {MAX_CHARS}].")
    for required in ("make.fun", "AI agents", "bounties"):
        if required not in text:
            raise ValueError(f"Missing key concept: {required}")
    return text.encode("utf-8")


def write_entry(output_dir: Path, payload: bytes) -> Path:
    """Write payload deterministically with mode 0644 and verify written bytes."""
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(payload)
    os.chmod(output_path, 0o644)
    if output_path.read_bytes() != payload:
        raise RuntimeError("Written artifact verification failed.")
    return output_path


def main() -> None:
    payload = validate_entry(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir, payload)


if __name__ == "__main__":
    main()
