# One Sentence, One Unpopular Truth

Entry for the make.fun competition
`u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e`.

## The entry

`main.py` (pure Python standard library, deterministic) writes one original
sentence to `/output/entry.txt`:

> People aren't too busy for you, they've just quietly ranked you below
> everything else.

86 characters, a single sentence: a brutally honest, slightly unpopular
truth about everyday life that people quietly agree with — nobody is ever
really "too busy", they have simply placed you lower on their list than
everything else competing for their time.

## Run

```sh
python3 main.py   # writes /output/entry.txt (mode 0644)
```

The program self-checks the gate before writing: 1–200 characters, not only
whitespace, exactly one sentence.
