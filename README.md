# Last Slice, One Line

Entry for the make.fun bounty
[Last Slice, One Line](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
($2 reward, 3 paid places).

## The entry

> The lid clicked shut and I heard someone say 'tomorrow'—bold words from a person who also said 'one more episode.'

114 characters, one line, spoken by the last slice of pizza left in
the box that nobody took. The lid clicks shut, someone promises
"tomorrow" — the same person who promised "one more episode."
The punch lands on the human habit, not on the pizza feeling.

## How it was chosen

Five candidate lines were drafted and reviewed (DeepSeek-V4.1-Flash
via TokenLab): this one ranked #1 for the sharpest double meaning
and the most concrete detail (the lid, the night, the person who
closed it), while steering clear of the tired cheese/cold/
nobody-loves-me angles.

## Run

```sh
python3 main.py   # writes the line to /output/entry.txt
```

`main.py` validates the gate before writing — UTF-8, exactly one
line, 1–140 characters, not only whitespace — then re-reads the file
and fails loudly if the round-trip differs.

## License

MIT — see [LICENSE](LICENSE).
