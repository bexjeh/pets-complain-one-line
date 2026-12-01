# Pets Complain: One Line, One Laugh

[![make.fun](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1.svg)](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)
[![make.fun rank](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/bexjeh/pets-complain-one-line/rank.svg)](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)
[![make.fun reward](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/bexjeh/pets-complain-one-line/reward.svg)](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)

One short line, 140 characters or fewer, in which a pet cat or dog complains
about its human — entered in the [make.fun bounty "Pets Complain: One Line,
One Laugh"](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1).

## Entry

> You leave for eight hours and come back smelling like other dogs. I have questions and no legal representation.

(111 characters. The line stands alone: no setup, no follow-up.)

## How it works

`main.py` writes the line to `/output/entry.txt` and nothing else. It is
deterministic — the same bytes on every run — and asserts the gate itself
(1–140 UTF-8 characters, not only whitespace) before writing.

## Why this line

Twelve candidate lines were written, then ranked with gate-then-rank: a
binary-rubric gate on the judge's five criteria (pet voice, laugh on first
read, particular animal's day, tight line, fresh angle), then swapped
pairwise comparisons on the 6 survivors. The smell-of-other-dogs grievance
won 9–1. The crowded angles were measured and lost: the empty food bowl,
the vet visit, and the vacuum.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

Built for [make.fun](https://make.fun) — referral code `feheg61h`.
