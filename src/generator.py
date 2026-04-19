import random
import re
import subprocess
import uuid
from pathlib import Path
import edge_tts
import imageio_ffmpeg

from src.models import VoiceInfo
from src.wav_combiner import combine_wav_files_in_dir
from src.settings import (
    PITCH_CHOICES,
    PROGRESS_LOG_EVERY_N_CLIPS,
    RATE_CHOICES,
    VOICE_POOL,
)


def sanitize_filename(text: str, max_len: int = 40) -> str:
    safe = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip()).strip("_")
    return (safe[:max_len] or "sentence").lower()


def get_random_voice() -> VoiceInfo:
    return random.choice(VOICE_POOL)


def calculate_number_of_clips(total_minutes: float, seconds_per_clip: float) -> int:
    return max(1, round(total_minutes * 60 / seconds_per_clip))


def create_sentence_dir(sentence: str, out_root: Path, sentence_idx: int) -> Path:
    sentence_slug = sanitize_filename(sentence)
    sentence_dir = out_root / f"sentence_{sentence_idx:02d}_{sentence_slug}"
    sentence_dir.mkdir(parents=True, exist_ok=True)
    return sentence_dir


def create_file_name(voice_info: VoiceInfo) -> str:
    return f"voice{voice_info['accent']}_{voice_info['gender'].lower()}_{uuid.uuid4()}.wav"


def convert_mp3_to_wav(mp3_path: Path, wav_path: Path) -> None:
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run(
        [
            ffmpeg_path,
            "-y",
            "-i",
            str(mp3_path),
            str(wav_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if mp3_path.exists():
        mp3_path.unlink()


def get_random_rate() -> str:
    return random.choice(RATE_CHOICES)


def get_random_pitch() -> str:
    return random.choice(PITCH_CHOICES)


def should_log_progress(clip_index: int, total_number_of_clips: int) -> bool:
    return (
            (clip_index + 1) % PROGRESS_LOG_EVERY_N_CLIPS == 0
            or clip_index == total_number_of_clips - 1
    )


def log_progress(clip_index: int, total_number_of_clips: int, approx_seconds_per_clip: float) -> None:
    print(
        f"Generated {clip_index + 1}/{total_number_of_clips} clips "
        f"(~{(clip_index + 1) * approx_seconds_per_clip / 60:.1f} min)"
    )


async def synthesize_one(text: str, sentence_dir: Path) -> None:
    voice = get_random_voice()
    rate = get_random_rate()
    pitch = get_random_pitch()

    file_name = create_file_name(voice_info=voice)
    wav_path = sentence_dir / file_name
    mp3_path = wav_path.with_suffix(".mp3")

    communicate = edge_tts.Communicate(text=text, rate=rate, pitch=pitch, voice=voice["name"])
    await communicate.save(str(mp3_path))
    convert_mp3_to_wav(mp3_path=mp3_path, wav_path=wav_path)


async def generate_for_sentence(
        sentence: str,
        sentence_idx: int,
        total_minutes: float,
        approx_seconds_per_clip: float,
        out_root: Path,
) -> None:
    number_of_clips = calculate_number_of_clips(total_minutes, approx_seconds_per_clip)
    print(f"Sentence {sentence_idx}: generating {number_of_clips} clips")
    sentence_dir = create_sentence_dir(sentence=sentence, out_root=out_root, sentence_idx=sentence_idx)

    for i in range(number_of_clips):
        await synthesize_one(text=sentence, sentence_dir=sentence_dir)
        if should_log_progress(i, number_of_clips):
            log_progress(i, number_of_clips, approx_seconds_per_clip)

    combine_wav_files_in_dir(sentence_dir=sentence_dir)
