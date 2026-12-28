<p align="center">
  <img src="assets/decoration.webp" alt="">
</p>

<h1 align="center">Golden Board</h1>

<p align="center"><i>Why and How to Teach Chess to Aliens</i></p>

Imagine receiving a square of four million black and white dots. You can tell someone made it on purpose. You have no idea who they are, what language they speak, or even which way up to hold it.

What would it take to get from there to playing chess?

**Golden Board is my attempt to fit the whole journey into a single message.** It teaches a reader how to decode the dots, learn chess from scratch and replay 64 complete games. It assumes a clean copy, a grasp of basic mathematics, a willingness to look for patterns and the ability to write simple programs. It assumes no shared language, culture or knowledge of chess.

[Read the illustrated guide](https://artemlegotin.com/golden-board) · [See the whole board](artifacts/GOLDEN-BOARD.png) · [Download the bits](artifacts/GOLDEN-BOARD.txt) · [Get the packed binary](artifacts/GOLDEN-BOARD.bin)

## Why Chess?

I love the idea behind the [Voyager Golden Record](https://en.wikipedia.org/wiki/Voyager_Golden_Record). If you had a chance to send a gift to another civilization, what would you choose?

I'd send chess. A handful of rules opens up an almost limitless world of possibilities. And once you know how to play, you can follow the choices two people made a hundred years ago. You can fall for the same trap, find a defense they missed or sit there wondering how anyone thought of that sacrifice.

## How to Read It

Golden Board has 2,048 rows of 2,048 binary cells. This fragment shows the top left corner, about 1.6% of the message.

<p align="center">
  <img src="assets/golden_board_fragment.png" alt="The first eight panels across the top of the square and the first rows of data beneath them">
</p>

The top strip is a visual primer, called the **bootstrap**. Its 32 panels start with counting. They show how to read numbers, find the boundaries of a record, check its contents and turn a sequence of numbers into a picture. A miniature working example gives the reader a way to check their interpretation before tackling the rest of the square.

Here are the first four panels.

<p align="center">
  <img src="assets/bootstrap_first_frames.png" alt="Four bootstrap panels introducing counting and binary numbers">
</p>

## How to Teach Without Words

Look at the two boards in this lesson. Near the center of the upper board are two pawns. One looks like the other turned upside down. On the lower board only one remains. Which one moved?

<p align="center">
  <img src="assets/lesson_example.png" alt="Two boards showing White's pawn on e4 capturing Black's pawn on d5. The row between them records the move.">
</p>

White's pawn moves diagonally from e4 to d5, taking Black's pawn. A reader has to discover what the shapes stand for, which squares the marks between the boards refer to and why one piece disappears. Even after working all that out, one picture leaves a good question open. Can a pawn also move diagonally into an empty square?

Usually it can't. But in a special capture called *en passant*, it can. To see why, you need to know what happened on the previous move. Now the message has to teach the reader how to follow a history.

The lessons show what happens when a single detail changes, ask the reader to predict an outcome and give feedback. A reader can also follow the worked answers, try another interpretation and come back. All the pictures and feedback are in the message itself.

The [course](docs/guide/lessons.md) covers 146 distinctions, from recognizing a piece to checking a claim of forced mate. It also offers fallible advice about things like development and king safety. Once the reader can follow a game, the anthology is theirs to explore.

## How I Test It

I use large language models (LLMs) as stand-ins for an unknown reader. Some trials start with raw bits. Others give the reader the decoded lessons and ask for predictions about positions missing from the message.

Since LLMs already know chess, I tested the same teaching methods with [Turngaze](docs/guide/turngaze.md), a game I invented, and saw readers work out unfamiliar rules and apply them to new positions.

One chess lesson shows why I find these trials useful. Two proposed proofs end with the same checkmate, but one also offers a move that leads to stalemate. Both readers who saw that contrast could spot the flaw in unfamiliar proofs, even when the bad move was buried in the middle.

That gives me more confidence in how Golden Board teaches. Whether another intelligence could understand it remains an open question. [Read about the trials](docs/guide/trials.md).

## What’s Inside

The entire message fits in 512 KiB.

| Part | Bits | Approx. share |
|---|---:|---:|
| Bootstrap | 131,072 | 3.1% |
| Lessons and exercises | 3,316,424 | 79.1% |
| 64 complete games | 744,136 | 17.7% |
| Index and checks | 2,624 | 0.1% |
| Unused space | 48 | <0.01% |
| **Total** | **4,194,304** | **100%** |

## How I Chose the Games

I chose games for the chess itself. I wanted brilliant attacks and surprising sacrifices, but also quiet strategy, clever defenses and beautiful endings. With room for 64 games, every choice meant leaving out hundreds of others.

The [anthology](inputs/anthology.pgn) spans 1909 to 2021. Its 6,890 individual moves lead to 39 wins for White, 16 for Black and 9 draws. The message carries the moves, results and every position along the way. Names, places and dates stay in the [human game index](docs/guide/game-index.md).

<details>
<summary>List of featured players</summary>

- Mikhail Botvinnik (9 games)
- Vladimir Kramnik (8 games)
- Anatoly Karpov (7 games)
- Garry Kasparov (7 games)
- Veselin Topalov (6 games)
- Levon Aronian (5 games)
- Bobby Fischer (4 games)
- Tigran Petrosian (4 games)
- Viswanathan Anand (4 games)
- Boris Spassky (3 games)
- José Raúl Capablanca (3 games)
- Magnus Carlsen (3 games)
- Mikhail Tal (3 games)
- Akiba Rubinstein (2 games)
- Alexander Alekhine (2 games)
- Alexei Shirov (2 games)
- David Bronstein (2 games)
- Emanuel Lasker (2 games)
- Jan Timman (2 games)
- Lev Polugaevsky (2 games)
- Max Euwe (2 games)
- Paul Keres (2 games)
- Samuel Reshevsky (2 games)
- Vasily Smyslov (2 games)
- Vasyl Ivanchuk (2 games)
- Wolfgang Unzicker (2 games)
- Alfred Brinckmann (1 game)
- Alireza Firouzja (1 game)
- Aron Nimzowitsch (1 game)
- Artur Yusupov (1 game)
- Bai Jinshi (1 game)
- Bent Larsen (1 game)
- Boris Gelfand (1 game)
- Ding Liren (1 game)
- Edward Lasker (1 game)
- Efim Bogoljubow (1 game)
- Efim Geller (1 game)
- Erich Eliskases (1 game)
- Frank James Marshall (1 game)
- Hans Berliner (1 game)
- Hans-Joachim Hecht (1 game)
- Henrique Mecking (1 game)
- Ian Nepomniachtchi (1 game)
- Judit Polgar (1 game)
- Karthikeyan Murali (1 game)
- Lazaro Bruzon Batista (1 game)
- Ljubomir Ljubojevic (1 game)
- Mark Taimanov (1 game)
- Michael Adams (1 game)
- Nigel Short (1 game)
- Nikolay Minev (1 game)
- Paul Johner (1 game)
- Peter Leko (1 game)
- Rashid Nezhmetdinov (1 game)
- Savielly Tartakower (1 game)
- Semyon Furman (1 game)
- Svetozar Gligoric (1 game)
- Ulf Andersson (1 game)
- Viktor Korchnoi (1 game)
- Wei Yi (1 game)
- Yakov Estrin (1 game)
- Yuri Averbakh (1 game)
</details>

## What Is It All For?

There is a special joy in sharing something you love.

We can teach the rules of chess from scratch, then let another mind explore a world shaped by centuries of human imagination – our ingenuity, ambition, mistakes, sacrifices, and moments of brilliance.

<p align="center">***</p>

Most likely, no one will ever receive this message.

But imagine someone, somewhere, discovering the position in which [Bf5 is played](https://www.youtube.com/watch?v=Pv5jbBd2Ezk&t=402s) and finding in it what we did. Even the smallest chance of that makes the whole thing worth trying.

I wish I could see their reaction.

## Build on It

I made Golden Board with a great deal of help from AI. The [illustrated guide](https://artemlegotin.com/golden-board) is my invitation to follow the decoding process yourself, one discovery at a time.

The first 32 panels know nothing about chess. You can study the [format](docs/guide/format.md), try the [reader](docs/guide/build.md#inspect-and-operate-documents-offline) or adapt the authoring tools to teach something else. I'd love to see what you make.

To verify the message and reproduce it locally, start with Python 3.14 and Node 22.

```sh
python3.14 gb setup --offline
./gb verify
./gb check fast
./gb reproduce --output build/reproduced
```

## License

Golden Board's original code, message, images and documentation are free to share, study, modify, and build upon for noncommercial purposes, with attribution and the required license notices. Commercial use of any of this material requires prior written permission from the copyright holder (me).

- **Code:** [Golden Board Noncommercial Software License](LICENSE).
- **Message and content:** [Creative Commons Attribution-NonCommercial 4.0](LICENSE-CONTENT.md)

Please credit [Artem Legotin](https://artemlegotin.com/) and link back to this project when sharing or adapting it.

```bibtex
@misc{golden_board,
  author = {Legotin, Artem},
  title = {{Golden Board}},
  url = {https://github.com/arlegotin/golden-board}
}
```

Third-party materials retain their own licenses. See [third-party notices](THIRD_PARTY_NOTICES.md) and [distribution](docs/guide/distribution.md) for their terms and compatibility limits. Permissions already granted under another license remain unaffected.

## Documentation Index

- [Documentation](docs/README.md) · [Release and verification](docs/status.md)
- [Guide](docs/guide/README.md)
  - [Origins](docs/guide/origins.md)
  - [Message](docs/guide/message.md)
  - [Artifacts](docs/guide/artifacts.md)
  - [Bootstrap](docs/guide/bootstrap.md)
  - [Format](docs/guide/format.md)
  - [Lessons](docs/guide/lessons.md)
  - [Games](docs/guide/games.md)
  - [Game Index](docs/guide/game-index.md)
  - [Architecture](docs/guide/architecture.md)
  - [What readers can infer](docs/guide/trials.md)
  - [Decisions](docs/guide/decisions.md)
  - [Build](docs/guide/build.md)
  - [Distribution](docs/guide/distribution.md)
- [History](docs/history/README.md)

---

<p align="center">
  <img src="assets/decoration_small.webp" alt="">
</p>
