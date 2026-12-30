# Why 45 minutes beats an hour

[Dayforth](README.md) · [Planner](planner.py) · [Tests](test_planner.py)

Suppose a study goal has 75 minutes left. There is a free hour before dinner and a spare half hour on Saturday. The shortest useful session is 30 minutes. Taking the whole hour leaves 15 minutes that cannot form a session. Leaving 15 minutes free tonight lets both sessions count.

## Contract

The caller supplies already-free windows in time order. Each window holds zero or one session, with duration in whole minutes. A plan may leave work unplaced. Maximize the scheduled total without exceeding the goal. Among equally good totals choose the lexicographically largest vector of session lengths. That gives earlier windows priority. An indivisible goal goes in the first window that can hold it, subject to the same minimum.

## Suffix dynamic programming

Let `G[i, r]` be the least work left unplaced when the remaining target is `r` and window `i` is next. With no windows left, `G[n, r] = r`.

- Skipping window `i` costs `G[i+1, r]`.
- Taking a block leaves a smaller target `j`. The valid range is `max(0, r - capacity[i]) ≤ j ≤ r - minimum`. Pick the lowest `G[i+1, j]` in that range.
- On a tie, take the smallest `j`. This maximizes the current block, and the suffix already prefers earlier blocks by induction.

As `r` grows, both ends of the range move right. A monotone deque keeps the best candidate at the front. Discard expired indices and strictly worse values. Equal values stay in order so the earliest eligible index wins. Each index enters once and leaves at most once per window.

For `n` windows and `T` minutes capped at usable capacity, the planner takes **O(n × (T + 1)) time and space**. Two rows suffice to compute the minimum gap. The implementation also stores each decision to reconstruct the plan. This is a short-horizon model. Second-level resolution or very long horizons would make the state space expensive.

## How to challenge the result

Run `python3 -m unittest -v`. The oracle enumerates every feasible assignment for three windows of zero to four minutes, a two-minute minimum and targets from zero to nine. It compares both the selected vector and the gap for 1,250 inputs. Separate cases exercise the real schedule, indivisible work, no capacity and ambiguous ties.

A planner for multiple activities still needs deadlines, protected intervals and an explicit cost for disturbing existing plans. The [blueprint](docs/BLUEPRINT.md) describes that larger problem.
