"""Validate the Kaneki atlas and render a state as a looping GIF."""
import argparse
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
STATES = {
    'idle': (0, [220, 160, 160, 160, 160, 220]),
    'running-right': (1, [90] * 8),
    'running-left': (2, [90] * 8),
    'waving': (3, [180] * 4),
    'jumping': (4, [140, 140, 140, 140, 280]),
    'failed': (5, [160] * 8),
    'waiting': (6, [180] * 6),
    'running': (7, [140] * 6),
    'review': (8, [180] * 6),
}


def load_atlas(path):
    with Image.open(path) as source:
        if source.size != (1536, 2288) or source.mode != 'RGBA':
            raise ValueError('Expected a 1536 x 2288 RGBA sprite sheet')
        atlas = source.copy()
    for row, durations in STATES.values():
        for column in range(8):
            cell = atlas.crop((column * 192, row * 208,
                               (column + 1) * 192, (row + 1) * 208))
            used = column < len(durations) or (row == 0 and column == 6)
            if bool(cell.getchannel('A').getbbox()) != used:
                raise ValueError(f'Unexpected empty or populated cell {row}, {column}')
    for row in (9, 10):
        for column in range(8):
            cell = atlas.crop((column * 192, row * 208,
                               (column + 1) * 192, (row + 1) * 208))
            if not cell.getchannel('A').getbbox():
                raise ValueError(f'Missing gaze cell {row}, {column}')
    return atlas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--atlas', type=Path, default=ROOT / 'kaneki.png')
    parser.add_argument('--state', choices=STATES, default='idle')
    parser.add_argument('--output', type=Path, default=ROOT / 'rendered.gif')
    parser.add_argument('--validate-only', action='store_true')
    args = parser.parse_args()
    try:
        atlas = load_atlas(args.atlas)
        if args.validate_only:
            print('Atlas structure is valid')
            return
        if args.output.resolve() == args.atlas.resolve():
            parser.error('Output must differ from the input atlas')
        if args.output.suffix.lower() != '.gif':
            parser.error('Output must use the .gif extension')
        row, durations = STATES[args.state]
        frames = [atlas.crop((i * 192, row * 208, (i + 1) * 192,
                              (row + 1) * 208)) for i in range(len(durations))]
        args.output.parent.mkdir(parents=True, exist_ok=True)
        frames[0].save(args.output, save_all=True, append_images=frames[1:],
                       duration=durations, loop=0, disposal=2, optimize=False)
        print(f'Saved {args.output}')
    except (OSError, ValueError) as error:
        parser.exit(1, f'Error: {error}\n')


if __name__ == '__main__':
    main()
