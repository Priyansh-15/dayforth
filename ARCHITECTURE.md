# Fit work around commitments

[Overview](README.md) · [Capture task](START_HERE.md) · [Product decisions](docs/BLUEPRINT.md)

## Today and the first interface

[planner.py](planner.py) accepts a target, a minimum session length and ordered free windows. It returns a block per window and any unplaced minutes. The [algorithm note](ALGORITHM.md) explains its tie-break and complexity. The current model assumes that someone has already removed protected time and resolved overlaps.

The first interface will store an Inbox locally. The following design shows how a saved idea can later become a plan.

```mermaid
flowchart TD
  A["Capture or edit"] --> B["Local Inbox"]
  B --> C["Confirm timing and priority"]
  C --> D["Schedule snapshot"]
  E["Locked commitments"] --> D
  D --> F["Derive free windows"]
  F --> G["Propose blocks and shortfall"]
  G --> H{"User accepts?"}
  H -->|Yes| I["Commit revision"]
  H -->|No| J["Keep previous plan"]
  I --> K["Replace reminder versions"]
```

## Choices and invariants

| Area | Design decision | Reason |
| --- | --- | --- |
| Capture | React, TypeScript and IndexedDB first | A one-line save should work with no account or network |
| Time | Keep a time zone, local intent, duration and injected clock | A recurring 7 pm reminder must survive travel and clock changes predictably |
| Planning | Keep the Python model as a reference. Port only with identical fixture results. | The optimized solver can be checked against exhaustive enumeration |
| Changes | Address edits by task ID and expected revision. Keep an undo record. | A stale edit must never silently overwrite a newer plan |
| Delivery | Tie every alert to a task revision. Recheck before sending. | Editing 7 pm to 7:30 must invalidate the earlier reminder |
| Later sync | Consider one Java/Quarkus service and PostgreSQL when multiple devices need coordination | Avoid a server dependency for the first local workflow |

**Rules that survive a redesign.** Protected blocks stay fixed. Scheduled plus unplaced minutes equal the goal. Missing a gym session can end that occurrence. A study goal may move within its week. Bud can propose a change through the same command validator as a manual edit. The user retains control.

## Proposed acceptance budgets

- **Capture.** Run 50 saves on a named phone with storage available. Target p95 below 250 ms from submit to confirmed persistence. Inject a failed write and an offline reload. Require zero lost or duplicate items.
- **Scheduling.** Keep all 1,250 small exhaustive comparisons passing. For a future weekly planner, simulate 100 seeded weeks of 50 activities with ten disruptions per week. No overlap, protected-time violations or unexplained missing minutes.
- **Stability.** Compare full replanning and local repair on identical inputs. Count deadline misses, unplaced work and unrelated blocks moved. Prefer repair only if it moves fewer unrelated blocks without increasing missed work. Target p95 under 200 ms per repair on the documented device.
- **Delivery.** Advance a fake clock through edits, snooze, undo and midnight. Require zero obsolete reminders. Distinguish app-open delivery from closed-app support in every report.

See the [release plan](docs/ROADMAP.md) for which experiments belong to each release.
