# Dayforth

[![Dayforth checks](https://github.com/Priyansh-15/dayforth/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/Priyansh-15/dayforth/actions/workflows/test.yml)

[Start here](START_HERE.md) · [Architecture](ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) · [Contributing](CONTRIBUTING.md)

**Tell it once. Know what to do next.**

Dayforth is a personal planner for days that change. It’s designed to remember a task, remind you when it matters and suggest what still fits when work runs late.

[Product blueprint](docs/BLUEPRINT.md) · [Save a thought and recover it after reload](START_HERE.md)

**Working today** · A small scheduling engine that redistributes one activity when the day changes. The app, reminders and conversational assistant are planned.

![Placing 45 minutes tonight and 30 on Saturday fits the full goal. Taking the full hour tonight leaves 15 minutes unplaced.](allocation.svg)

## Run the scheduling example

With Python 3.10+ and no dependencies, run the following from the repository root.

```sh
python3 planner.py
python3 planner.py --target 75 --windows 60 30
python3 -m unittest -v
```

Try the case a greedy planner misses. You need 75 minutes, have windows of 60 and 30 minutes, and need at least 30 minutes per session. Taking the full hour strands 15 minutes. [The planner](planner.py) chooses **45 + 30** and fits all the work.

The [dynamic program](ALGORITHM.md) maximizes minutes placed, then prefers earlier windows. Add `--single` for indivisible work or change `--minimum` to adjust the smallest useful session. It takes already-free, disjoint windows as input. Calendar conflicts and multiple competing tasks are future work. [The tests](test_planner.py) compare its decisions against exhaustive search over 1,250 small cases.

## Why I’m building it

I keep tasks in my head or on sticky notes. When I get a free hour, I tend to pick whatever comes to mind first. I can have time for something important and still forget to do it.

I want to capture a thought once and get back to what I was doing. Later, I want one useful suggestion without having to reorganize my calendar.

## What happens when work runs late?

I’ve set aside two hours for graph algorithms on Wednesday. Dinner and family time start at 8:30 pm. A useful study session takes at least 30 minutes.

A conversation I want the finished app to support follows.

> **Me** — I’m free at 7:30 tonight. Keep dinner and family time as planned.
>
> **Bud** — You have an hour for graphs before dinner. I moved the other hour to Saturday at 9 am. You can undo that move.

**Bud** is the assistant’s default name. You’ll be able to rename it, choose how it encourages you, or make the same change manually.

| If I’m free at… | Tonight | Saturday | Sunday | Still unscheduled |
| --- | ---: | ---: | ---: | ---: |
| 6:30 pm | 120 min | — | — | — |
| 7:30 pm | 60 min | 60 min | — | — |
| 8:15 pm | — | 60 min | 30 min | 30 min |

At 8:15, the remaining 15 minutes are too short for a session. With only 90 minutes free this weekend, Dayforth should show the gap and leave dinner alone.

## What comes first

1. **Capture** a thought in one line. Save unclear entries in the Inbox.
2. **Remember** the commitment. Set a reminder, change it once and retire the old alert.
3. **Choose** a next action. Show why it fits and let me override it.

The [first milestone](docs/ROADMAP.md) is small enough to try on a real workday. Adaptive planning follows. Conversation comes after the manual controls work.

## The engineering question

**How much of a schedule needs to change when one commitment moves?**

I’ll compare rebuilding a plan from scratch with repairing just the affected blocks. Both approaches must respect protected time and account for every minute. The comparison will track missed work, unrelated blocks moved and time to replan.

The [worked example](docs/BLUEPRINT.md) defines expected outcomes. The first five cases run in the test suite. The comparison between full and partial replanning is still ahead.
