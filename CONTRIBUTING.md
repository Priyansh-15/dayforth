# Working on Dayforth

[First task](START_HERE.md) · [Design](ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md)

## Report a case

Describe one disruption that gives an unexpected schedule. Include ordered free windows, remaining work, minimum session length, splitting policy and your expected blocks.

## Reproduce the baseline

Use Python 3.10 or newer from the repository root. The example runs offline.

```sh
python3 -m unittest -v
python3 planner.py
python3 planner.py --target 75 --windows 60 30
```

## Review the change

Extend the [planner tests](test_planner.py) with a case that fails before the change. Check the total, the shortfall and tie-breaking order. For a small scheduler change, compare with exhaustive search. For time-sensitive behavior, use a controlled clock and demonstrate undo or retry.

Use an invented schedule. Leave calendar exports, reminder tokens, personal databases and real contact details outside the repository.

## Participation

No open-source license has been selected. For now, please use issues for fictional reproductions and design feedback. Discuss reuse terms before submitting code.
