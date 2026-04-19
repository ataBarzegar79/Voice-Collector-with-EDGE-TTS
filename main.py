import asyncio
from pathlib import Path
from src.generator import generate_for_sentence
from src.runtime import get_arguments, print_initial_information, validate_sentences


async def main() -> None:
    args = get_arguments()
    validate_sentences(sentences=args['sentences'])

    out_root = Path(args['output_dir'])
    out_root.mkdir(parents=True, exist_ok=True)
    print_initial_information(args=args, out_root=out_root)

    for idx, sentence in enumerate(args['sentences'], start=1):
        await generate_for_sentence(
            sentence=sentence,
            sentence_idx=idx,
            total_minutes=args['minutes_per_sentence'],
            approx_seconds_per_clip=args['seconds_per_clip'],
            out_root=out_root,
        )
    print("Done!")


if __name__ == "__main__":
    asyncio.run(main())
