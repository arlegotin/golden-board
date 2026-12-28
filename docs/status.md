# Golden Board 1.1.0

The [canonical message](guide/artifacts.md) occupies 2,048 × 2,048 binary cells.
It teaches [146 distinctions](guide/lessons.md) and carries [64 complete games](guide/games.md)
with 6,890 plies and 6,954 playback positions. The [full layout](guide/message.md#what-fills-the-square)
leaves six bytes unused. The release tag is `v1.1.0`. The grammar uses
engineering revision 9. Neither number appears in the square.

## Teaching evidence

The [mating lesson](guide/trials.md#can-you-win-and-does-your-proof-hold-up)
shows why a winning position can still have a faulty proof. In two comparisons
with new positions, readers who saw the paired examples identified the flaw
even when the faulty choice came last or in the middle. The [trial guide](guide/trials.md)
explains what the readers received, which interpretations remained open and
how prior chess knowledge limits the conclusions.

## Technical verification

The [verification record](release/verification.json) covers the three file
formats, all 16 clean presentations, the five document bodies, every game
and the generated illustrations. The [manifest](../artifacts/manifest.json)
gives the exact sizes and hashes. The checks run offline and do not repeat
recipient trials.

Run `./gb verify` to check the canonical files. Follow [build and development](guide/build.md)
to reproduce the message and compare every move with the source.
