"""Documentation views must add no black pixels outside exact canonical panels."""
import binascii
import hashlib
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

from golden_board.clean_carrier import decode_serial
from golden_board.document import decode_document

ROOT = Path(__file__).resolve().parents[1]


def pixels(path):
    data = path.read_bytes()
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    width, height, depth, colour, compression, filtering, interlace = struct.unpack('>IIBBBBB', data[16:29])
    assert (depth, colour, compression, filtering, interlace) == (1, 0, 0, 0, 0)
    cursor, compressed = 8, bytearray()
    while cursor < len(data):
        size = int.from_bytes(data[cursor:cursor+4], 'big')
        kind = data[cursor+4:cursor+8]
        body = data[cursor+8:cursor+8+size]
        check = int.from_bytes(data[cursor+8+size:cursor+12+size], 'big')
        assert binascii.crc32(kind+body) & 0xffffffff == check
        if kind == b'IDAT': compressed.extend(body)
        cursor += size+12
    stride = (width+7)//8
    rows = zlib.decompress(compressed)
    assert len(rows) == height*(stride+1)
    black = bytearray()
    for row in range(height):
        assert rows[row*(stride+1)] == 0
        scanline = rows[row*(stride+1)+1:(row+1)*(stride+1)]
        black.extend(1-((scanline[i//8] >> (7-i%8)) & 1) for i in range(width))
    return width, height, black


class GuideImageTests(unittest.TestCase):
    def generate(self, output):
        return subprocess.run([sys.executable, str(ROOT/'tools/render-guide-images.py'),
                               '--output', str(output)], cwd=ROOT, capture_output=True, text=True)

    def test_all_panels_exact_and_no_extra_pixels_in_margins(self):
        artifact = (ROOT/'artifacts/GOLDEN-BOARD.bin').read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/'views'
            run = self.generate(out)
            self.assertEqual(run.returncode, 0, run.stderr)
            for group in range(4):
                width, height, remainder = pixels(out/f'bootstrap-{group*8+1:02d}-{group*8+8:02d}.png')
                self.assertEqual((width, height), (1104, 560))
                for local in range(8):
                    ordinal = group*8+local
                    x, y = (4+68*(local%4))*4, (4+68*(local//4))*4
                    for row in range(64):
                        source = artifact[row*256+ordinal*8:row*256+ordinal*8+8]
                        expected = bytes((byte >> bit) & 1 for byte in source for bit in range(7,-1,-1) for _ in range(4))
                        for dy in range(4):
                            start = (y+row*4+dy)*width+x
                            self.assertEqual(remainder[start:start+256], expected)
                            remainder[start:start+256] = bytes(256)
                self.assertFalse(any(remainder), 'Guide-added ink outside the original panels')
            self.assertEqual((out/'bootstrap-strip.png').read_bytes(),
                             (ROOT/'docs/guide/images/bootstrap-clarity/bootstrap-strip.png').read_bytes())

    def test_readme_crops_preserve_every_current_artifact_cell(self):
        artifact = (ROOT/'artifacts/GOLDEN-BOARD.bin').read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/'views'
            run = self.generate(out)
            self.assertEqual(run.returncode,0,run.stderr)
            for name,cols,rows,scale in (('bootstrap-first-frames.png',256,64,2),
                                         ('golden-board-fragment.png',512,128,1)):
                width,height,actual = pixels(out/name)
                self.assertEqual((width,height),(cols*scale,rows*scale))
                for row in range(rows):
                    packed = artifact[row*256:row*256+cols//8]
                    expected = bytes((byte >> bit)&1 for byte in packed
                                     for bit in range(7,-1,-1) for _ in range(scale))
                    for dy in range(scale):
                        start = (row*scale+dy)*width
                        self.assertEqual(actual[start:start+width],expected)

    def test_readme_lesson_renders_the_complete_carried_capture(self):
        bodies = decode_serial((ROOT/'artifacts/GOLDEN-BOARD.txt').read_bytes())['documents']
        records = decode_document(bodies[3])['records']
        trace = records[records[3111]['display']]
        cells = list(records[trace['initial']]['cells'])
        for step in trace['steps'][:5]:
            for index, token in step:
                cells[index] = token
        self.assertEqual(len(cells), 230)

        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)/'views'
            run = self.generate(output)
            self.assertEqual(run.returncode, 0, run.stderr)
            image = output/'lesson-example.png'
            self.assertTrue(image.is_file(), 'The guide renderer must emit the pawn-capture illustration')
            width, height, actual = pixels(image)
            self.assertEqual((width, height), (420, 966))
            for index, token in enumerate(cells):
                glyph = records[token]
                rows, cols = glyph['rows'], glyph['cols']
                mask = int.from_bytes(glyph['mask'], 'big')
                top, left = divmod(index, 10)
                expected = bytearray(42*42)
                for bit in range(rows*cols):
                    if mask & (1 << (8*len(glyph['mask'])-1-bit)):
                        y, x = divmod(bit, cols)
                        y = 6*(y+(7-rows)//2)
                        x = 6*(x+(7-cols)//2)
                        for dy in range(6):
                            start = (y+dy)*42+x
                            expected[start:start+6] = bytes([1])*6
                tile = b''.join(actual[(top*42+y)*width+left*42:(top*42+y)*width+(left+1)*42]
                                for y in range(42))
                self.assertEqual(tile, expected, f'Carried tile {index} (glyph {token})')

    def test_checked_in_views_are_current_and_existing_outputs_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/'views'
            run = self.generate(out)
            self.assertEqual(run.returncode, 0, run.stderr)
            before = {p.name: p.read_bytes() for p in out.iterdir()}
            self.assertEqual(len(before), 8)
            for name, data in before.items():
                target = ({'bootstrap-first-frames.png': ROOT/'assets/bootstrap_first_frames.png',
                           'golden-board-fragment.png': ROOT/'assets/golden_board_fragment.png',
                           'lesson-example.png': ROOT/'assets/lesson_example.png'}
                          .get(name,ROOT/'docs/guide/images/bootstrap-clarity'/name))
                self.assertEqual(data,target.read_bytes())
            self.assertNotEqual(self.generate(out).returncode, 0)
            self.assertEqual(before, {p.name: p.read_bytes() for p in out.iterdir()})
        self.assertEqual(hashlib.sha256((ROOT/'artifacts/GOLDEN-BOARD.bin').read_bytes()).hexdigest(),
                         '79af0160d24c033962322b9ecdbb4749e201ea65141e932b0aae212f1fefe68d')
