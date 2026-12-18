# ARA 2090 · Robot Pet Notebook

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 2090 robot pet dock demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 2090 logo" width="96" align="left">

**A charging dock for robot pets in therapy and at home — log sessions,
calm change, care burden and the limits that keep real contact real.**

ARA 2090 is a notebook for robot pets (seal, cat, dog, bird, dino) in
therapy, home, school and care settings. For each entry you log sessions
per week, minutes per session, engagement, stress before/after,
maintenance minutes, monthly cost, real animal/human contact kept,
allergy context, whether the pet is believed alive and whether it records
data. It returns a benefit score, a care-burden score, a limit-risk
score, a suitability score, a verdict (keep / adjust / reconsider), flags
and notes. Everything runs on your machine: no account, no telemetry, no
external network, zero dependencies (Python 3 standard library only).

<br clear="left">

![Robot pet dock page with notebook entries](assets/print.png)

## What it does

- **Benefit score (0–100)** — engagement (50 pts), calm gain from stress
  before/after (30) and regular sessions up to 7/week (20); a stress
  increase subtracts up to 20.
- **Care burden (0–100)** — maintenance up to 180 min/week (40), cost up
  to 300/month (35) and session time up to 600 min/week (25).
- **Limit risk (0–100)** — thin real contact under 3 h/week (30),
  believed to be alive (25), records data (25) and no calm gain (20).
- **Flags & notes** — no calm gain, replacing real contact, believed
  alive, records data, high maintenance, high cost; plus positive notes
  such as allergy-friendly, strong calm gain and therapy-supervised.
- **Trilingual dock page** — complete interface in English (default),
  Portuguese and Spanish, with a visible EN/PT/ES selector and the
  preference saved in `localStorage`. Cyan charging arch, sleeping pet
  and battery bars; click an entry to inspect its bars, flags and notes.

## Demo (fictional data, 2026-12-18)

```text
$ ./bin/ara2090 demo
ARA 2090 — Robot Pet Notebook (demo, 2026-12-18)
- P2 Allergy-Safe Cat at Home     suitability  73.3 keep        benefit 61.0 burden 21.0 limit-risk 0.0 calm +2.0
- P1 Harbor Seal at the Clinic    suitability  69.7 adjust      benefit 57.6 burden 27.8 limit-risk 0.0 calm +3.0
- P5 Always-Recording Bird        suitability  30.1 reconsider  benefit 46.0 burden 88.7 limit-risk 90.0 calm -1.0
6 entries · mean suitability 59.6 · mean calm gain +1.5 · 1240 min/week · cost 720/month · best: Allergy-Safe Cat at Home
```

![Suitability vs care burden chart](assets/grafico.svg)

## How to run

Requires Python 3.10+. No install step.

```sh
./bin/ara2090 demo                        # offline demo
./bin/ara2090 demo --json                 # demo as JSON
./bin/ara2090 demo --lang pt              # demo title in Portuguese
./bin/ara2090 notebook exemplo/pets.json  # your entries
./bin/ara2090 grafico assets/grafico.svg  # regenerate the chart
./bin/ara2090 serve                       # http://127.0.0.1:20900/
./bin/ara2090 --version
make check                                # tests + chart diff + demo + example
```

Input JSON is a list of entries or `{"entries":[...]}`; see
`exemplo/pets.json` for the exact fields and ranges.

## API (local only, 127.0.0.1:20900)

- `GET /api/health` → `{"ok":true,"agente":"ara2090","porta":20900}`
- `GET /api/demo` → the demo notebook as JSON
- `POST /api/notebook` with `{"entries":[...]}` → full analysis as JSON

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The i18n tests verify that the EN/PT/ES dictionaries share the exact same
key set, that the served HTML embeds all three with the selector, English
default and `localStorage` preference, and that the three READMEs exist
and link to each other.

## Privacy

Local and private by design: the server binds only to `127.0.0.1:20900`,
there is no CDN, no telemetry and no external network call, and your
notebook data never leaves the machine. If a robot pet records data, that
is the pet's behavior to audit — this notebook only flags that you told it
so.

## Honest limits

This is a notebook over numbers you log. It observes nothing by itself
and makes **no therapeutic claim**: it does not replace professional
care, a real animal, human company or the maker's safety guidance. Calm
and engagement are subjective observations, and a good suitability score
is not evidence that a robot pet works for a given person — that needs
proper evaluation with the care team.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
