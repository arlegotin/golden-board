"""Remove inert development metadata and unreferenced local glyph definitions."""
from .document import decode_document, encode_document

def clean_document(body, *, advanced=False, fingerprint=None):
    document = decode_document(body)
    records = document['records']
    removed_tables = []
    if advanced:
        table, trace = records.get(848), records.get(853, {})
        if (not isinstance(fingerprint,bytes) or len(fingerprint)!=32
                or table != {'kind':5, 'id':848, 'rows':1, 'cols':32,
                     'values':list(fingerprint)}
                or records.get(854, {}).get('display') != 853
                or trace.get('kind') != 3 or trace['data'] != [847,848,849,850,851]
                or [r['id'] for r in records.values()
                    if r['kind'] == 5 and r['values'] == list(fingerprint)] != [848]
                or [r['id'] for r in records.values()
                    if r['kind'] == 3 and 848 in r['data']] != [853]):
            raise ValueError('Extra fingerprint location/content changed; inspect before removal.')
        del records[848]
        trace['data'].remove(848)
        removed_tables.append(848)
    used = set()
    for record in records.values():
        if record['kind'] == 2:
            used.update(record['cells'])
        elif record['kind'] == 3:
            used.update(glyph for step in record['steps'] for _, glyph in step)
    unused = [ident for ident, record in records.items()
              if record['kind'] == 1 and ident not in used]
    for ident in unused:
        del records[ident]
    result = encode_document(document['entries'], list(records.values()))
    return result, {'unused_glyph_ids':unused, 'removed_sha_tables':removed_tables,
                    'saved_bytes':len(body)-len(result)}
