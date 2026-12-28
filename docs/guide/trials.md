# What can a reader learn from the message?

Suppose a reader predicts every square of the final board correctly. Does that
mean they know what a particular mark beside it means? There are two separate
questions. A chess player may already know how to reach that position. And
two interpretations of the mark may fit every example the reader has seen.

Golden Board uses large language models as readers to look for these gaps.
The most informative responses include a prediction, the examples that support
it and, sometimes, a second prediction under an equally plausible reading.

## What readers receive

| Question | Starting material | Evidence to look for |
|---|---|---|
| Can a reader reconstruct the message? | A stream of bits, its length and neutral instructions | A submitted decoder that reproduces the boundaries and the contents when run in isolation |
| Can a reader infer the conventions? | A decoded collection of pictures, tables, links and practice feedback | A proposed meaning tied to specific examples before any new problems appear |
| Can a reader use that meaning? | Unseen cases with the teaching material still available | A first prediction, intermediate results and a way to distinguish competing readings |

The [raw reconstruction studies](../history/experiments.md#raw-reconstruction)
apply to the exact observations tested. In an end-to-end trial the decoder's own
verified output must supply the material for interpretation. The teaching
studies below start with a verified export from the project's decoder. This
lets a reader investigate the examples even if they couldn't find the first
byte of the message on their own.

A complete passive export includes practice answers, just as the message does.
The assessment uses separate cases. Readers can use local computation and
consult the supplied material throughout. They record an interpretation before
seeing the cases, then submit their first answers before any guided questions.
A later discovery is useful evidence of what helped. It leaves the first response
on record.

## What if the reader already knows chess?

The [Turngaze study](turngaze.md) uses an invented game to test the same
teaching methods on unfamiliar rules. Readers could predict new positions,
yet still find two plausible meanings for a mark in a game record. The useful
test for chess is to find a convention that even an experienced player has to
learn from Golden Board itself.

## Can you win, and does your proof hold up?

White has a king on f3 and a queen on f4. Black has a lone king on g1.
After **Kg3** and Black's only reply, **Kh1**, White has a choice. Consider
the two proposals in [the mating lesson](lessons.md#exact-facts-and-useful-guidance).

| Proposal | First move offered to White | Last move offered to White | Judgment |
|---|---|---|---|
| A | Qc1, checkmate | Qf1, checkmate | Accept |
| B | Kf2, stalemate | Qf1, checkmate | Reject |

These are alternative moves from the same position. Both proposals show the
same checkmate last. White can force a win in either case by choosing Qf1.
The second proposal also recommends a move that draws. A proof may leave out
attacking moves, but every move it offers must work against every defense,
including available draw claims.

You can find the pair in document 5, page 806, steps 28 and 29. Pages 704 and
710 carry the branches. The [regression test](../../tests/test_advanced_course.py)
checks the moves, results and identical last pictures.

## How readers used the contrast

Two sets of three fresh GPT-6 Pro sessions compared three complete versions of the
lessons. Within each set, all readers received the same 28 new applications.
The second set used different positions. Eight cases in each set were crucial.
They offered a winning choice alongside a choice that failed, sometimes
because a defense was missing further down the line.

| Examples available to the reader | First response to the eight mixed cases in each set |
|---|---|
| Two wins accepted, a draw beside a win rejected, as in Golden Board | Both readers rejected all eight incomplete or unsound proofs and cited the contrast before seeing the cases. |
| Two wins accepted, two draws rejected | Both readers left all eight judgments open. |
| No accepted pair of attacking choices and no mixed example | One reader accepted all eight because a win was available. The other left all eight open. |

The comparison readers could also calculate the answer under the intended rule.
Their uncertainty pinpointed a choice the lesson had left to them. The readers
who saw the mixed example used it even when the unsuccessful choice came last
or in the middle. Both also supplied the correct results and final boards for
all 28 applications in their set.

## What the evidence supports

These are observations from separate conversations with one reported model configuration.
Each conversation supplies many related answers. The studies give evidence
that a particular example helped readers choose between two meanings. Readers
knew chess, had directions to the relevant material and could consult it while
answering. Changing the example also changes visible features such as the number
of winning lines. The two readers who saw the mixed example both had the middle
slot in the planned order.

Other readings can still fit the lesson. Checking only the first attacking
choice gives the right judgment on both examples above. This is why the
assessment varies the order. The results leave open how a chess novice would
find the lesson, how much anyone retains, and what another intelligence could
make of the whole square.

The [historical findings](../history/experiments.md) distinguish raw, continued,
cooperative and guided work. The [verification record](../release/verification.json)
covers reproducible engineering checks. It contains no model responses.
