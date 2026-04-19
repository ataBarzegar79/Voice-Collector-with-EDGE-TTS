import argparse

from src.settings import (
    DEFAULT_MINUTES_PER_SENTENCE,
    DEFAULT_SECONDS_PER_CLIP,
    DEFAULT_SENTENCES,
    OUTPUT_DIR,
)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate multi-accent English TTS clips for two sentences."
    )
    parser.add_argument(
        "--sentence",
        action="append",
        default=DEFAULT_SENTENCES,
        help=(
            "Sentence text. Provide values, for example: "
            "--sentence \"Please open the door\" --sentence \"I will call you in ten minutes\""
        ),
    )
    parser.add_argument(
        "--minutes-per-sentence",
        type=float,
        default=DEFAULT_MINUTES_PER_SENTENCE,
        help=(
            "Target total minutes of audio for each sentence "
            f"(default: {DEFAULT_MINUTES_PER_SENTENCE})."
        ),
    )
    parser.add_argument(
        "--seconds-per-clip",
        type=float,
        default=DEFAULT_SECONDS_PER_CLIP,
        help=f"Approximate clip duration in seconds (default: {DEFAULT_SECONDS_PER_CLIP}).",
    )
    parser.add_argument(
        "--output-dir",
        default=OUTPUT_DIR,
        help="Directory for generated audio clips.",
    )
    return parser.parse_args()
