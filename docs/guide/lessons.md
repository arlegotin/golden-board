# The lessons

The course starts before the board. A learner first needs to distinguish a symbol
from a quantity, a cell address from its contents, and selecting from submitting.
Chess then uses the same pictures, references and actions.

The curriculum has 17 families, labelled T0–T16, and **146 required distinctions**.
These are coverage obligations, not a count of screens. One lesson may establish
several related distinctions; several examples may be needed for one distinction.

## The learning path

| Family | Subject | Obligations |
|---|---|---:|
| T0 | Counting, grids, records, references and interaction | 8 |
| T1 | Board, sides, piece identities, setup and turn | 6 |
| T2 | All six movement and capture families | 12 |
| T3 | Control, check and legal movement | 6 |
| T4 | Checkmate and stalemate | 6 |
| T5 | Castling | 14 |
| T6 | En passant | 6 |
| T7 | Promotion | 12 |
| T8 | Position and history | 8 |
| T9 | Practical endings, declarations, claims and scores | 14 |
| T10 | Reading moves and complete game records | 6 |
| T11 | Exact tactical relations | 8 |
| T12 | Exact pawn and file relations | 9 |
| T13 | Elementary mating geometry | 8 |
| T14 | Limited strategic guidance | 11 |
| T15 | A practical move-check routine | 7 |
| T16 | Exploring the anthology | 5 |

Document 1 carries the representation lessons. Document 3 introduces the board,
pieces and king safety. Document 4 develops the special rules, history and game
reading. Document 5 handles the remaining relations, mating and guidance. Document
2 supplies the games those skills make readable.

## How a lesson teaches

A worked example shows an input and its result. A contrast changes something that
matters: a blocker, the moving side, a right retained from earlier play. Practice
asks the learner to predict or complete a result, with explicit carried feedback.
The passive route shows the full explanation without making a correct response
the price of admission.

Each piece type has two unfamiliar 5 × 5 glyphs, one for each side, related by a
180° rotation. Their identities emerge from setup, movement and repeated
relationships. The names “bishop” and “knight” are labels used in this guide.

## Distinctions the course cannot blur

**Control and legal movement.** A pinned piece can still control a square.
A friendly piece can be defended without being capturable. A king capture must
be tested after the captured piece has gone and any line behind it has opened.

**A board and its history.** Identical occupancy can come with different turns,
castling rights, en-passant opportunities or repetition counts. Histories are
carried from legal play, with explicit shared segments and complete boundary
snapshots. The player follows those records; it does not reconstruct history
from the picture.

**The special moves.** Castling includes both pieces and tests the king's origin,
transit and destination. Returning a king or rook does not restore a lost right.
En passant expires immediately and removes a pawn off the destination square.
Promotion requires an explicit choice among queen, rook, bishop and knight.

**An opportunity and an ending.** A current threefold position or 100 halfmoves
without a pawn move or capture makes the corresponding claim available. The
claim is an explicit event. Checkmate, stalemate, agreement, resignation and a
recorded score have separate meanings.

## Exact facts and useful guidance

Tactical and pawn lessons establish observable relations: attacks, captures,
defenders, pins, forks, pawn structure and files. Strategic guidance uses those
facts but retains its limits. A material count or development principle does not
prove the best move.

Mating instruction includes king-and-queen and king-and-rook methods, avoiding
stalemate, and a finite assessed mating family. A played line demonstrates that
the line works. A proof must cover every defense, including eligible draw
claims. The attacking side may choose which moves to include. Each move it
includes must win.

Two examples start from the same position and show the same final checkmate.
In one, both attacking choices mate. In the other, the first choice leads
to stalemate. That draw invalidates the second proof even though the attacker
still has a winning move.

The move-check routine brings the subjects together: check the position and its
history, the move's legality, the resulting king safety and tactical consequences,
then apply limited strategic guidance. There is no engine ranking behind it.

## The chess boundary

Golden Board teaches the project's practical orthodox-chess profile. It includes
ordinary play, special moves, checkmate/stalemate, resignation, draw agreement,
current-position claims, and the three common dead classes: king versus king,
king and bishop versus king, and king and knight versus king.

Clocks, touch-move, arbiter penalties, intended-move claim procedure, automatic
fivefold/75-move adjudication, variants and a general dead-position solver are
outside this profile. An unsupported case is not silently given an exact verdict.

Next: [the games](games.md).

References: [coverage inventory](../../content/coverage.toml),
[practical chess contract](../../spec/chess.md),
[how readers interpret a proof](trials.md#can-you-win-and-does-your-proof-hold-up).
