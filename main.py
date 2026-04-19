import asyncio
import random
import re
import uuid
from pathlib import Path
from src.settings import VOICE_POOL, DEFAULT_SENTENCES, OUTPUT_DIR, SEC_PER_VOICE, TOTAL_MIN_PER_SENTENCE
from src.argument_parser import parse_arguments
import edge_tts


def sanitize_filename(text: str, max_len: int = 40) -> str:
    safe = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip()).strip("_")
    return (safe[:max_len] or "sentence").lower()


def get_random_voice() -> dict:
    return random.choice(VOICE_POOL)


def calculate_number_of_clips(total_minutes: float, seconds_per_clip: float) -> int:
    return max(1, round(total_minutes * 60 / seconds_per_clip))


def make_dir_sentence(sentence: str, out_root: Path, sentence_idx: int) -> Path:
    sentence_slug = sanitize_filename(sentence)
    sentence_dir = out_root / f"sentence_{sentence_idx:02d}_{sentence_slug}"
    sentence_dir.mkdir(parents=True, exist_ok=True)
    return sentence_dir


def create_file_name(voice_info: dict) -> str:
    return f"voice{voice_info['accent']}_{voice_info['gender'].lower()}_{uuid.uuid4()}.mp3"


async def synthesize_one(text: str, sentence_dir: Path) -> None:
    voice = get_random_voice()
    rate = get_random_rate()
    pitch = get_random_pitch()

    file_name = create_file_name(voice_info=voice)
    clip_path = sentence_dir / file_name

    communicate = edge_tts.Communicate(text=text, rate=rate, pitch=pitch, voice=voice['name'])
    await communicate.save(str(clip_path))


def get_random_rate() -> str:
    return random.choice(["-10%", "-5%", "+0%", "+5%", "+10%"])


def get_random_pitch() -> str:
    return random.choice(["-4Hz", "-2Hz", "+0Hz", "+2Hz", "+4Hz"])


def out_put_should_be_created(voice_index: int, total_number_of_clips: int) -> bool:
    return (voice_index + 1) % 25 == 0 or voice_index == total_number_of_clips - 1


def generate_information_at_output(voice_index: int, total_number_of_clips: int, approx_seconds_per_clip):
    print(
        f"Sentence {voice_index}: generated {voice_index + 1}/{total_number_of_clips} clips "
        f"(~{(voice_index + 1) * approx_seconds_per_clip / 60:.1f} min)"
    )


async def generate_for_sentence(sentence: str,
                                sentence_idx: int,
                                total_minutes: float,
                                approx_seconds_per_clip: float,
                                out_root: Path
                                ) -> None:
    number_of_clips = calculate_number_of_clips(total_minutes, approx_seconds_per_clip)
    print('number of clips: ', number_of_clips)
    sentence_dir = make_dir_sentence(sentence=sentence, out_root=out_root, sentence_idx=sentence_idx)

    for i in range(number_of_clips):
        await synthesize_one(text=sentence, sentence_dir=sentence_dir)
        if out_put_should_be_created(i, number_of_clips):
            generate_information_at_output(i, number_of_clips, approx_seconds_per_clip)


def fail_if_sentences_are_not_enough(sentences: list[str]) -> None:
    if len(sentences) < 2:
        raise ValueError("Please provide at least two sentences using --sentence.")


def get_arguments() -> dict:
    terminal_arguments = parse_arguments()
    return {
        'sentences': terminal_arguments.sentence if terminal_arguments.sentence else DEFAULT_SENTENCES,
        'minutes_per_sentence': terminal_arguments.minutes_per_sentence if terminal_arguments.minutes_per_sentence
        else TOTAL_MIN_PER_SENTENCE,
        'seconds_per_voice': terminal_arguments.seconds_per_clip if terminal_arguments.seconds_per_clip
        else SEC_PER_VOICE,
        'output_dir': terminal_arguments.output_dir if terminal_arguments.output_dir else OUTPUT_DIR,
    }


def generate_initial_information(args: dict, out_root: Path):
    print("Starting TTS generation...")
    print(f"Sentences: {len(args['sentences'])}")
    print(f"Target minutes per sentence: {args['minutes_per_sentence']}")
    print(f"Approx seconds per clip: {args['seconds_per_voice']}")
    print(f"Output: {out_root.resolve()}")


async def main() -> None:
    args = get_arguments()
    fail_if_sentences_are_not_enough(sentences=args['sentences'])

    out_root = Path(OUTPUT_DIR)
    out_root.mkdir(parents=True, exist_ok=True)
    generate_initial_information(args=args, out_root=out_root)

    for idx, sentence in enumerate(args['sentences'], start=1):
        await generate_for_sentence(
            sentence=sentence,
            sentence_idx=idx,
            total_minutes=args['minutes_per_sentence'],
            approx_seconds_per_clip=args['seconds_per_voice'],
            out_root=out_root,
        )
    print("Done!")


if __name__ == "__main__":
    asyncio.run(main())
