"""Piece masks preserve identities, content and canonical unused bits."""
from copy import deepcopy
import unittest

from golden_board.course_author import CourseAuthor
from golden_board.document import decode_document, encode_document
from golden_board.piece_glyphs import apply_piece_glyphs


# Independent literal masks in piece-ID order:
# pawn, knight, bishop, rook, queen, king.
EXPECTED_MASK_HEX = (
    '21084f80', '3919ff80', '211dff80', '8c63ff80', 'ad7fff80', '76ffff80',
    'f9084200', 'ffcc4e00', 'ffdc4200', 'ffe31880', 'ffff5a80', 'ffffb700',
)


def fixture(use_pieces=True):
    author=CourseAuthor()
    cells=list(range(32,44)) if use_pieces else [0]
    trace=author.trace([cells,cells[::-1]],rows=1,cols=len(cells))
    return author.encode([trace])


class PieceGlyphTests(unittest.TestCase):
    def test_exact_masks_role_order_rotation_and_zero_padding(self):
        doc=decode_document(apply_piece_glyphs(fixture()))
        masks=[]
        for ident, expected in enumerate(EXPECTED_MASK_HEX, start=32):
            record = doc['records'][ident]
            self.assertEqual((record['kind'], record['rows'], record['cols']), (1, 5, 5))
            self.assertEqual(bytes(record['mask']).hex(), expected, f'Glyph {ident}')
            padded = f"{int.from_bytes(record['mask'], 'big'):032b}"
            self.assertEqual(padded[25:], '0000000')
            masks.append(padded[:25])
        self.assertEqual(len(set(masks)), 12)
        for white, black in zip(masks[:6], masks[6:]):
            self.assertEqual(white[::-1], black)

    def test_only_piece_masks_change_same_size_and_idempotent(self):
        before=fixture();after=apply_piece_glyphs(before)
        old,new=decode_document(before),decode_document(after)
        self.assertEqual(len(before),len(after))
        self.assertEqual(old['entries'],new['entries'])
        self.assertEqual(set(old['records']),set(new['records']))
        for ident,record in old['records'].items():
            expected=deepcopy(new['records'][ident])
            if 32<=ident<=43:
                self.assertNotEqual(record['mask'],expected['mask'])
                expected['mask']=record['mask']
            self.assertEqual(record,expected)
        self.assertEqual(apply_piece_glyphs(after),after)

    def test_incomplete_wrong_kind_or_wrong_dimensions_refused(self):
        for change in ('missing','kind','dimensions'):
            doc=decode_document(fixture(False))
            if change=='missing':del doc['records'][32]
            elif change=='kind':doc['records'][32]={'kind':5,'id':32,'rows':1,'cols':1,'values':[1]}
            else:doc['records'][32].update(rows=1,cols=1,mask=[128])
            raw=encode_document(doc['entries'],list(doc['records'].values()))
            with self.subTest(change=change),self.assertRaisesRegex(ValueError,'piece glyph'):
                apply_piece_glyphs(raw)

    def test_palette_metadata_identifies_public_masks(self):
        import hashlib
        from golden_board import piece_glyphs
        document = decode_document(apply_piece_glyphs(fixture()))
        masks = b''.join(bytes(document['records'][ident]['mask']) for ident in range(32, 44))
        self.assertEqual(piece_glyphs.PALETTE_SHA256, hashlib.sha256(masks).hexdigest())
        self.assertEqual(piece_glyphs.PALETTE_SHA256,
                         'ff53f5a6e2abf6bb6d298d88eaae3d2a9e2b350fa6d65ab6ff8d694a707b0d59')
        self.assertEqual(piece_glyphs.REVISION, 'rotated-5x5-v1')


if __name__=='__main__':unittest.main()
