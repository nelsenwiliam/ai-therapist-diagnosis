# Your AI Therapist's Diagnosis

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-8A2BE2.svg)](https://make.fun/bounty/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41)

Entry for the [make.fun](https://make.fun) bounty
**[Your AI Therapist's Diagnosis](https://make.fun/bounty/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41)**:
write the funniest single-line diagnosis an AI therapist hands its human,
200 characters or less.

## The line

> Diagnosis: your inner critic got promoted to CEO, fired your inner child, and now charges you rent for living in your own head.

## Run

```sh
python3 main.py   # writes the diagnosis to /output/entry.txt
```

Pure Python standard library, no dependencies. `main.py` checks the line is
1–200 characters of non-whitespace UTF-8 text before writing it.

## How the line was chosen

Ten candidate lines were drafted and scored against the house judge's brief
(clinical therapist voice, a turn the reader never sees coming, tight and
quotable, fresh). See [CANDIDATES.md](CANDIDATES.md) for the full list and
the scoring notes. The winner: the inner critic promoted to CEO, firing the
inner child and charging rent for living in your own head — deadpan, fresh,
and the laugh lands on the last clause.

## License

MIT — see [LICENSE](LICENSE).
