# Design decisions

## What does the reader have to know?

The reader needs a way to follow references, draw a grid and change the
contents of specified cells. That's enough to replay a game. The message carries
both the move and the changes it makes to the picture. The generic player
never needs to know how a knight moves.

This costs space, but it makes every position available for inspection.
Comparing only the final board would miss an incorrect update that a later
move happens to undo. The [builder](architecture.md) checks each frame and
each available action against the [records](format.md).

## Why include the answers?

An unfamiliar mark might mean “try again,” or the reader might be looking at
the start of a different problem. Requiring a correct answer to advance would
make a mistake about the interface a barrier to the rest of the course.

Readers can select a response, change their mind, commit, inspect the feedback
and retry. A passive route through the same material exposes the alternatives
and explanations without requiring a response. Both routes use data in the
message. The [trials](trials.md) use separate problems to test what readers
can do on their own.

## How can a picture explain a mistake?

Consider a move that would expose the player's king. Showing the exposed king helps
explain the rejection. But that position never becomes the position in play.
The lesson distinguishes the attempted move, the hypothetical board and the
position the player keeps. [King safety](../history/experiments.md#king-safety-and-retained-state)
is one place where readers can understand each picture yet confuse their roles.

The same issue arises in [game playback](../history/experiments.md#presentation-roles).
A record contains the whole game. A request can cover just its opening moves.
A subsequent jump can show a particular event elsewhere. To check a reader's
interpretation we need to know which of those views they are describing.

## What makes a convincing example?

Two examples can end with the same checkmate and still tell us different
things. A proof that offers the attacker a draw alongside a win makes a
false promise about one of its choices. The [mating lesson](trials.md#can-you-win-and-does-your-proof-hold-up)
shows the two proposals in consecutive steps. The last position alone cannot
explain the different judgments.

Other claims call for different evidence. Legal moves and available draw
claims have exact answers under the [practical rules](../../spec/chess.md).
Material values of 1, 3, 3, 5 and 9 are rough guidance. Development, control of
the center and king safety can inform a decision without proving which move
is best. The [course](lessons.md) keeps these uses separate.

## What fits in the square?

The [capacity ledger](message.md#what-fills-the-square) counts every picture,
choice, feedback path, reference, check and game. Only six bytes remain.
Several design choices make the full collection fit.

* A move uses six bits each for origin and destination and three for promotion.
  One high bit remains unused in the two-byte value. The [packing code](../../src/golden_board/move_packing.py)
  and [independent check](../../tools/audit-move-packing.mjs) cover every move.
* Histories with common openings share those moves. Explicit boundaries preserve
  the information needed for castling rights, en passant and repetition.
* The five documents can run across row boundaries. Each section appears once.
  The reader checks the inventory, lengths, checksums and six zero bytes at the
  end. These checks can detect a mismatch. They cannot restore missing data.

The [canonical files](artifacts.md) fix the panel layout, symbols and every
cell of the square. A different drawing changes the message. Release numbers
belong to the human documentation and Git tags.
