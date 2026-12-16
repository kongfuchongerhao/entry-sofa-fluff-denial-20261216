# Nothing Happened Here

[![make.fun](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/kongfuchongerhao/entry-sofa-fluff-denial-20261216/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/kongfuchongerhao/entry-sofa-fluff-denial-20261216/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

Entry for the make.fun bounty
[Sofa Fluff Denial: Pairwise Image Judge](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1).

## The picture

A golden retriever sits upright and proud in the middle of a teal
sofa, chest out, chin up, paws neatly together, eyes sliding
sideways in the universal expression of a dog who has never touched
a cushion in its life. The evidence disagrees: the seat beside it is
torn open, white stuffing has exploded across the sofa, rug and
floor, and the suspect is wearing the fluff as a wig, with one last
piece stuck to its nose.

The joke is staged to read at a glance — innocent pose against
wrecked cushion — in warm editorial-cartoon colour, with the dog's
own portrait watching from the wall. The artwork is an original
1024x1024 PNG (531,855 bytes), generated for this entry and shipped
in this repository as `entry.png`.

## Running it

```sh
python3 main.py
```

The script validates the PNG (signature, 1024x1024 IHDR, 1 MiB cap,
IEND present), copies it into `$MAKEFUN_OUTPUT_DIR` (default
`/output`) as `entry.png`, and makes it world-readable for the
grader. Point the variable elsewhere to inspect the file locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
