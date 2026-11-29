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
                '2': (93017, '931c1a8be0524d6bf24296015c1101021251a00fc5ac8a529115548d763c0eaa'),
                '3': (35296, 'e455992fc5fea09abbfa6e62d7a1c86c3ad416bc6e93759727a2279d508b01d2'),
                '4': (195452, '5803047e91c8e07bbdbb40140aaf912c938baa8d4f8b7a41bae3c9509567d2ce'),
                '5': (169171, 'a2c1e3031d318da6513077db5a65e26ce350affa892c2feaa6e09be39d69d112'),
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
                             '036acfa10bdc8fa217bf78f529963123a32be0b618400430d97426b6ebec85c3')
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
