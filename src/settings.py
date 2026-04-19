import os
import json
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def load_sentences() -> list[str]:
    fallback = [
        "What is the weather in Helsinki?",
        "What is the weather in Paris?",
    ]
    sentences_path = Path(__file__).resolve().parent.parent / "sentences.json"
    try:
        data = json.loads(sentences_path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return fallback

    sentences = data.get("sentences") if isinstance(data, dict) else None
    if not isinstance(sentences, list):
        return fallback

    parsed = [item.strip() for item in sentences if isinstance(item, str) and item.strip()]
    return parsed or fallback


DEFAULT_SENTENCES = load_sentences()
DEFAULT_MINUTES_PER_SENTENCE = os.getenv("DEFAULT_MINUTES_PER_SENTENCE", 10)
DEFAULT_SECONDS_PER_CLIP = os.getenv("DEFAULT_SECONDS_PER_CLIP", 3)
OUTPUT_DIR = 'output'
PROGRESS_LOG_EVERY_N_CLIPS = 25
COMBINATION_BUFFER_IN_SECONDS = 1

RATE_CHOICES = ["-10%", "-5%", "+0%", "+5%", "+10%"]
PITCH_CHOICES = ["-4Hz", "-2Hz", "+0Hz", "+2Hz", "+4Hz"]

VOICE_POOL = [
    {"name": "en-US-JennyNeural", "gender": "Female", "accent": "US"},
    {"name": "en-AU-NatashaNeural", "gender": "Female", "accent": "AU"},
    {"name": "en-AU-WilliamMultilingualNeural", "gender": "Male", "accent": "AU"},
    {"name": "en-CA-ClaraNeural", "gender": "Female", "accent": "CA"},
    {"name": "en-CA-LiamNeural", "gender": "Male", "accent": "CA"},
    {"name": "en-GB-LibbyNeural", "gender": "Female", "accent": "GB"},
    {"name": "en-GB-MaisieNeural", "gender": "Female", "accent": "GB"},
    {"name": "en-GB-RyanNeural", "gender": "Male", "accent": "GB"},
    {"name": "en-GB-SoniaNeural", "gender": "Female", "accent": "GB"},
    {"name": "en-GB-ThomasNeural", "gender": "Male", "accent": "GB"},
    {"name": "en-HK-SamNeural", "gender": "Male", "accent": "HK"},
    {"name": "en-HK-YanNeural", "gender": "Female", "accent": "HK"},
    {"name": "en-IE-ConnorNeural", "gender": "Male", "accent": "IE"},
    {"name": "en-IE-EmilyNeural", "gender": "Female", "accent": "IE"},
    {"name": "en-IN-NeerjaExpressiveNeural", "gender": "Female", "accent": "IN"},
    {"name": "en-IN-NeerjaNeural", "gender": "Female", "accent": "IN"},
    {"name": "en-IN-PrabhatNeural", "gender": "Male", "accent": "IN"},
    {"name": "en-KE-AsiliaNeural", "gender": "Female", "accent": "KE"},
    {"name": "en-KE-ChilembaNeural", "gender": "Male", "accent": "KE"},
    {"name": "en-NG-AbeoNeural", "gender": "Male", "accent": "NG"},
    {"name": "en-NG-EzinneNeural", "gender": "Female", "accent": "NG"},
    {"name": "en-NZ-MitchellNeural", "gender": "Male", "accent": "NZ"},
    {"name": "en-NZ-MollyNeural", "gender": "Female", "accent": "NZ"},
    {"name": "en-PH-JamesNeural", "gender": "Male", "accent": "PH"},
    {"name": "en-PH-RosaNeural", "gender": "Female", "accent": "PH"},
    {"name": "en-SG-LunaNeural", "gender": "Female", "accent": "SG"},
    {"name": "en-SG-WayneNeural", "gender": "Male", "accent": "SG"},
    {"name": "en-TZ-ElimuNeural", "gender": "Male", "accent": "TZ"},
    {"name": "en-TZ-ImaniNeural", "gender": "Female", "accent": "TZ"},
    {"name": "en-US-AnaNeural", "gender": "Female", "accent": "US"},
    {"name": "en-US-AndrewMultilingualNeural", "gender": "Male", "accent": "US"},
    {"name": "en-US-AndrewNeural", "gender": "Male", "accent": "US"},
    {"name": "en-US-AriaNeural", "gender": "Female", "accent": "US"},
    {"name": "en-US-AvaMultilingualNeural", "gender": "Female", "accent": "US"},
    {"name": "en-US-AvaNeural", "gender": "Female", "accent": "US"},
    {"name": "en-US-BrianMultilingualNeural", "gender": "Male", "accent": "US"},
    {"name": "en-US-BrianNeural", "gender": "Male", "accent": "US"},
    {"name": "en-US-ChristopherNeural", "gender": "Male", "accent": "US"},
    {"name": "en-US-EmmaMultilingualNeural", "gender": "Female", "accent": "US"},
    {"name": "en-US-EmmaNeural", "gender": "Female", "accent": "US"},
    {"name": "en-US-EricNeural", "gender": "Male", "accent": "US"},
    {"name": "en-US-GuyNeural", "gender": "Male", "accent": "US"},
    {"name": "en-US-MichelleNeural", "gender": "Female", "accent": "US"},
    {"name": "en-US-RogerNeural", "gender": "Male", "accent": "US"},
    {"name": "en-US-SteffanNeural", "gender": "Male", "accent": "US"},
    {"name": "en-ZA-LeahNeural", "gender": "Female", "accent": "ZA"},
    {"name": "en-ZA-LukeNeural", "gender": "Male", "accent": "ZA"},
]
