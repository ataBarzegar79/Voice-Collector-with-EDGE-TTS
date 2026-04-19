from pathlib import Path

from src.argument_parser import parse_arguments
from src.models import AppArgs
from src.settings import OUTPUT_DIR


def get_arguments() -> AppArgs:
    terminal_arguments = parse_arguments()
    return {
        "sentences": terminal_arguments.sentence,
        "minutes_per_sentence": terminal_arguments.minutes_per_sentence,
        "seconds_per_clip": terminal_arguments.seconds_per_clip,
        "output_dir": terminal_arguments.output_dir if terminal_arguments.output_dir else OUTPUT_DIR,
    }


def validate_sentences(sentences: list[str]) -> None:
    if len(sentences) < 1:
        raise ValueError("Please provide at least one sentence using --sentence.")


def print_initial_information(args: AppArgs, out_root: Path) -> None:
    print("Starting TTS generation...")
    print(f"Sentences: {len(args['sentences'])}")
    print(f"Target minutes per sentence: {args['minutes_per_sentence']}")
    print(f"Approx seconds per clip: {args['seconds_per_clip']}")
    print(f"Output: {out_root.resolve()}")
