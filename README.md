# Voice Collector

Generate multi-accent English speech clips as WAV files using Edge TTS.

## Setup

1. Create and activate your virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

Optional arguments:

- `--sentence "..."` (can be repeated)
- `--minutes-per-sentence 10`
- `--seconds-per-clip 3`
- `--output-dir output`

## Configuration

- Numeric defaults are loaded from `.env`.
- Default sentences are loaded from `sentences.json`.
- If sentence loading fails, built-in defaults are used.

## Output

Generated WAV clips are saved under:

- `output/sentence_XX_<sentence_slug>/`
