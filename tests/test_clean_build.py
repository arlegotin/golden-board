from pathlib import Path
import hashlib,json,tempfile,unittest
from golden_board.clean_build import build_clean
from golden_board.clean_carrier import decode_serial
from golden_board.document import decode_document
from tests.test_piece_glyphs import EXPECTED_MASK_HEX
ROOT=Path(__file__).resolve().parents[1]

class CleanBuildTests(unittest.TestCase):
    def test_actual_complete_content_retains146_and64_with_exact_player_routes(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'build') as tmp:
            from golden_board.piece_glyphs import REVISION, PALETTE_SHA256
            dest=Path(tmp)/'candidate';r=build_clean(ROOT,dest)
            # The post-transform bytes must be the identity named by EVERY
            # emitted binding, including per-product copies used for routes.
            all_bindings=json.loads((dest/'bindings.json').read_bytes())
            for rows in all_bindings.values():
                for row in rows:
                    self.assertEqual(row['document_sha256'],r['documents'][str(row['section'])]['sha256'])
            for name,section in (('generic',1),('foundation',3),('practical',4),('advanced',5)):
                for rows in json.loads((dest/f'content/{name}/bindings.json').read_bytes()).values():
                    for row in rows:self.assertEqual(row['document_sha256'],r['documents'][str(section)]['sha256'])
            self.assertEqual(r['piece_glyph_style'],REVISION)
            self.assertEqual(r['piece_glyph_palette_sha256'],PALETTE_SHA256)
            self.assertEqual(r['game_count'],64)
            self.assertEqual(r['authored_strata'],146)
            self.assertEqual(r['pending_strata'],0)
            self.assertTrue(r['full_course'] and r['full_product_fit'])
            self.assertFalse(r['release_ready'])
            self.assertTrue(r['canonical_exact'])
            self.assertEqual((r['wire_version'],r['payload_capacity_bytes']),(9,507904))
            self.assertEqual((r['stored_sections'],r['logical_sections']),(6,6))
            self.assertEqual(r['used_payload_bytes']+r['reserve_bytes'],507904)
            expected = {
                '1': (13245, '7daf1b687c18826243ae21772debb863056fa02cda285037ce20cfddac401f4a'),
                '2': (93017, '821ae9ca76b6bee862de6444871448daadde0317b70088fbf47e256248e0715b'),
                '3': (35296, 'ca1ca688dc987dfff8b803c0113a45e87bab45ed470b10e12067db55d8cfc8bb'),
                '4': (195452, '2a4dcec0ae41ec1d9358c8d07248dff384fd3185f382a9370992387f1e51d435'),
                '5': (169171, '78a7e3d5af74d3ae3888c3374f676cbc9f38a169e2c9b7f9318b4b90280fe886'),
            }
            self.assertEqual(set(r['documents']), set(expected))
            for ident, (size, digest) in expected.items():
                with self.subTest(document=ident):
                    self.assertEqual(r['documents'][ident]['bytes'], size)
                    self.assertEqual(r['documents'][ident]['sha256'], digest)
                    records = decode_document((dest/f'documents/{ident}.bin').read_bytes())['records']
                    masks = tuple(bytes(records[i]['mask']).hex() for i in range(32, 44) if i in records)
                    self.assertEqual(masks, () if ident == '1' else EXPECTED_MASK_HEX)
            self.assertEqual(r['artifact_sha256'],
                             '3064d1cb7f7ccca2d57309527f684f27c6c219e9fca0858b86f60884ce30cf7d')
            self.assertEqual(r['reserve_bytes'],1395)
            self.assertEqual(sum(r['cell_ledger'].values()),4194304)
            self.assertTrue(r['player']['foundation']['passive_without_response'])
            self.assertTrue(r['player']['practical']['passive_without_response'])
            self.assertNotEqual(r['documents']['5']['sha256'],'0ecc3d2934c710f1a4b8af1100babf11bd0653f26ce9553a922812ec4818a0e3')
            self.assertTrue(r['player']['advanced']['all_actions_exact'])
            recovered=decode_serial((dest/'serial.txt').read_bytes())
            for ident,payload in recovered['documents'].items():self.assertEqual(payload,(dest/f'documents/{ident}.bin').read_bytes())
            with self.assertRaises(ValueError):build_clean(ROOT,dest)
            again=build_clean(ROOT,Path(tmp)/'again')
            self.assertEqual(r['artifact_sha256'],again['artifact_sha256'])
            self.assertEqual((dest/'GOLDEN-BOARD.bitplane').read_bytes(),(Path(tmp)/'again/GOLDEN-BOARD.bitplane').read_bytes())

if __name__=='__main__':unittest.main()
