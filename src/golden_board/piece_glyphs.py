"""The canonical 5×5 chess piece masks in stable piece-ID order."""
import hashlib
from .document import decode_document, encode_document

REVISION = 'rotated-5x5-v2'

# Internal piece order is pawn, knight, bishop, rook, queen, king.
WHITE_ROWS = (
    ('00100', '00100', '00100', '00100', '11111'),
    ('11100', '00100', '00110', '11111', '11111'),
    ('00100', '00100', '01110', '11111', '11111'),
    ('10001', '10001', '10001', '11111', '11111'),
    ('10101', '10101', '11111', '11111', '11111'),
    ('01110', '11011', '11111', '11111', '11111'),
)


_WHITE_BITS = tuple(''.join(rows) for rows in WHITE_ROWS)
# A half-turn reverses the 25 row-major cells. Pad each mask after rotation.
_MASKS = tuple(
    (int(bits if side == 0 else bits[::-1], 2) << 7).to_bytes(4, 'big')
    for side in range(2) for bits in _WHITE_BITS
)
PALETTE_SHA256 = hashlib.sha256(b''.join(_MASKS)).hexdigest()


def apply_piece_glyphs(data: bytes) -> bytes:
    """Replace twelve validated masks; preserve all other inert document data."""
    document = decode_document(data)
    for ident, mask in enumerate(_MASKS, start=32):
        record = document['records'].get(ident)
        if (record is None or record['kind'] != 1
                or (record['rows'], record['cols']) != (5, 5)):
            raise ValueError(f'Expected a complete 5x5 piece glyph at {ident}.')
        record['mask'] = list(mask)
    return encode_document(document['entries'], list(document['records'].values()))
