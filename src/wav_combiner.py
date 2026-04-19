import wave
from pathlib import Path
from src.settings import COMBINATION_BUFFER_IN_SECONDS
from src.models import WavFileStruct


def load_wav_files(sentence_dir: Path) -> list[Path]:
    wav_files = sorted(
        file_path
        for file_path in sentence_dir.glob("*.wav")
        if not file_path.name.lower().startswith("combined_")
    )
    if not wav_files:
        raise ValueError(f"No WAV files found in {sentence_dir.name}")
    return wav_files


def create_wav_file_structure(wave_file: Path) -> WavFileStruct:
    with wave.open(str(wave_file), "rb") as first_file:
        channels = first_file.getnchannels()
        sample_width = first_file.getsampwidth()
        sample_rate = first_file.getframerate()
        frame_count_for_buffer = int(sample_rate * COMBINATION_BUFFER_IN_SECONDS)
        silence_buffer = b"\x00" * frame_count_for_buffer * channels * sample_width
    return {
        'channels': channels,
        'sample_width': sample_width,
        'sample_rate': sample_rate,
        'silence_buffer': silence_buffer
    }


def set_file_structure_to_wav_file(combined_file: wave.Wave_write, wav_file_structure: WavFileStruct):
    combined_file.setnchannels(wav_file_structure['channels'])
    combined_file.setsampwidth(wav_file_structure['sample_width'])
    combined_file.setframerate(wav_file_structure['sample_rate'])


def fail_if_wav_file_is_not_valid(source_file, wav_file_structure: WavFileStruct):
    if (
            source_file.getnchannels() != wav_file_structure['channels']
            or source_file.getsampwidth() != wav_file_structure['sample_width']
            or source_file.getframerate() != wav_file_structure['sample_rate']
    ):
        raise ValueError(f"Incompatible WAV format in {source_file.name}")


def combine_wav_files_in_dir(sentence_dir: Path) -> None:
    wav_files = load_wav_files(sentence_dir)
    combined_path = sentence_dir / f"combined_{sentence_dir.name}.WAV"
    wav_file_structure = create_wav_file_structure(wav_files[0])

    with wave.open(str(combined_path), "wb") as combined_file:
        set_file_structure_to_wav_file(combined_file, wav_file_structure)
        for index, wav_file_path in enumerate(wav_files):
            with wave.open(str(wav_file_path), "rb") as source_file:
                fail_if_wav_file_is_not_valid(source_file, wav_file_structure)
                combined_file.writeframes(source_file.readframes(source_file.getnframes()))

            if index < len(wav_files) - 1:
                combined_file.writeframes(wav_file_structure['silence_buffer'])

    if combined_path is not None:
        print(f"Combined file created: {combined_path.name}")
