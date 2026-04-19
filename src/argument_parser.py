import argparse


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate multi-accent English TTS clips for two sentences."
    )
    parser.add_argument(
        "--sentence",
        action="append",
        help=(
            "Sentence text. Provide values, for example: "
            "--sentence \"Please open the door\" --sentence \"I will call you in ten minutes\""
        ),
    )
    parser.add_argument(
        "--minutes-per-sentence",
        type=float,
        default=25.0,
        help="Target total minutes of audio for each sentence (default: 25).",
    )
    parser.add_argument(
        "--seconds-per-clip",
        type=float,
        default=3.0,
        help="Approximate clip duration in seconds (default: 3).",
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Directory for generated audio and manifests.",
    )
    return parser.parse_args()
