from typing import TypedDict


class VoiceInfo(TypedDict):
    name: str
    gender: str
    accent: str


class AppArgs(TypedDict):
    sentences: list[str]
    minutes_per_sentence: float
    seconds_per_clip: float
    output_dir: str
