#!/usr/bin/env python3
"""Render the canonical bootstrap crops and README lesson illustration."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from golden_board.clean_carrier import decode_symbols, unpack_bits
from golden_board.document import decode_document
from golden_board.raster import write_binary_png


def _render_lesson_example(path: Path, body: bytes):
    records = decode_document(body)['records']
    # The foundation course's worked capture-removal example at seek 5.
    trace = records[records[3111]['display']]
    frame = records[trace['initial']]
    frame_rows, frame_cols = frame['rows'], frame['cols']
    if (frame_rows, frame_cols) != (23, 10) or len(trace['steps']) < 5:
        raise ValueError('The pawn-capture example no longer fits this illustration.')
    cells = list(frame['cells'])
    for step in trace['steps'][:5]:
        for index, token in step:
            cells[index] = token
    pitch = 7
    width, height = frame_cols*pitch, frame_rows*pitch
    canvas = bytearray(width*height)
    for index, token in enumerate(cells):
        glyph = records[token]
        rows, cols = glyph['rows'], glyph['cols']
        top = (index//frame_cols)*pitch + (pitch-rows)//2
        left = (index%frame_cols)*pitch + (pitch-cols)//2
        for row in range(rows):
            start = (top+row)*width + left
            for col in range(cols):
                bit = row*cols + col
                canvas[start+col] = (glyph['mask'][bit//8] >> (7-bit%8)) & 1
    write_binary_png(path, width, height, bytes(canvas), scale=6)


def render(output: Path):
    artifact = (ROOT / 'artifacts/GOLDEN-BOARD.bin').read_bytes()
    identity = json.loads((ROOT / 'artifacts/manifest.json').read_bytes())['forms']['bin']
    if len(artifact) != identity['bytes'] or hashlib.sha256(artifact).hexdigest() != identity['sha256']:
        raise ValueError('Canonical artifact identity mismatch.')
    # Black means one.
    full = unpack_bits(artifact)
    strip = full[:2048*64]
    output.mkdir(parents=True, exist_ok=False)
    write_binary_png(output / 'bootstrap-strip.png', 2048, 64, strip, scale=8)
    width, height = 276, 140
    for group in range(4):
        canvas = bytearray(width * height)
        for local in range(8):
            panel = group * 8 + local
            left, top = 4 + (local % 4) * 68, 4 + (local // 4) * 68
            for row in range(64):
                source = row * 2048 + panel * 64
                target = (top + row) * width + left
                canvas[target:target + 64] = strip[source:source + 64]
        name = f'bootstrap-{group * 8 + 1:02d}-{group * 8 + 8:02d}.png'
        write_binary_png(output / name, width, height, canvas, scale=4)

    # README crops show the same exact cells, without guide margins.
    first = b''.join(full[row*2048:row*2048+256] for row in range(64))
    fragment = b''.join(full[row*2048:row*2048+512] for row in range(128))
    write_binary_png(output/'bootstrap-first-frames.png',256,64,first,scale=2)
    write_binary_png(output/'golden-board-fragment.png',512,128,fragment)
    documents = decode_symbols(full)['documents']
    _render_lesson_example(output/'lesson-example.png', documents[3])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True, help='A new output directory')
    args = parser.parse_args()
    try:
        render(args.output)
    except (ValueError, OSError) as error:
        parser.exit(1, str(error) + '\n')


if __name__ == '__main__':
    main()
