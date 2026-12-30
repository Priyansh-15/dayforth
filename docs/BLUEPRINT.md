# Dayforth · Product blueprint

[README](../README.md) · [Release plan](ROADMAP.md)

**Product promise** — Tell Dayforth once. It remembers, reminds you and suggests a next step that fits the time you actually have.

**First user** — A working engineer balancing an unpredictable job, interview preparation, personal projects and family commitments. Anyone with a changing day should be able to use the same defaults.

**Success** — I use Dayforth on ordinary days and when plans fall apart. I spend less time remembering and rearranging commitments, and I can explain why the planner made each change. A private build can meet this goal.

**Scope** — These decisions describe the intended experience across versions. The release plan defines what ships first. Timings in the examples are illustrative. The immediate scope excludes commercial launch, signup growth and workplace integrations.

### Dayforth and Bud

Dayforth is the planner. **Bud** is the assistant’s default display name. The user can rename the assistant under Settings → Assistant or restore Bud at any time. The new name applies to future suggestions, chat and reminders across devices. A rename leaves schedules, permissions and past activity intact.

The default tone is friendly and supportive. Adapt to confirmed progress, time available and explicit preferences. Offer a neutral style and opt-in direct encouragement. Never use a coaching message to bypass a reminder limit. The user can turn off encouragement and continue using reminders.

> **Bud** — You’ve done four of the five sessions you planned. There’s room for one more tomorrow. Want me to save that time?

**Acceptance check** — Rename Bud to Sam on a phone. After sync, the laptop shows Sam on the next suggestion. Reset the name and confirm that Bud returns. Neither edit changes the next task or schedules an extra alert.

## 1. What opening Dayforth should feel like

| Surface | What the user gets |
| --- | --- |
| Quick Add | One field, accessible everywhere. The title is enough. |
| Now | One doable action, a short reason and the relevant controls. If nothing fits, say so. |
| Up Next | Up to three upcoming activities. No dashboard of every unfinished item. |
| Full day | Expand the timeline, move a block, resize it or undo a change. Provide touch and keyboard alternatives to dragging. |
| Progress | A small, factual update based on confirmed activity. No daily report to fill out. |

Start with a real task. Ask for notification permission when someone first sets a reminder. Introduce schedules, protected hours and goals as the user needs them. Keep advanced controls out of the initial form.

## 2. From a thought to an action

| What someone says or types | Planned response |
| --- | --- |
| “Remind me to call Dad tomorrow at 7 pm.” | Show the resolved date and local time, save the reminder and offer Edit or Undo. |
| “Follow up on ABC-42.” | Keep the ID as plain text. Use the selected Work context or Inbox if uncertain. |
| “Explore Rust someday.” | Save to Someday. It stays outside scheduling and overdue counts. |
| “That thing about retries.” | Keep the original words in Inbox. Ask only when an essential detail blocks a requested action. |
| “I’ve got 45 minutes.” | Suggest a useful activity that fits, with an alternative. Respect minimum session length. |
| “I studied for 40 minutes earlier.” | Record it once, reconcile overlapping timer entries and revise the remaining target. |

Early versions recognize a small set of clear time expressions. Later, free-form conversation uses the same actions. Always show what was saved. An uncertain time like “at seven” needs clarification before a reminder is promised.

### Keep work and personal life separate

Work supports optional project → epic → story → task nesting and a separate Miscellaneous list. A reminder can exist on its own. Personal supports tasks, projects, goals and routines. Both contribute to one daily plan. Selecting Work or Personal filters details while keeping the other workspace's occupied time reserved.

Manual entry is always available. No workplace sign-in, automatic imports, message scanning or location tracking. Use made-up examples in demos. Let users hide notification details and exclude work content from assistant requests.

## 3. Rules for a day that changes

**Scheduling order**

1. Reserve locked events, protected commitments and user-declared unavailable time. A locked item requires an explicit user edit or unlock. Moving a protected item requires approval.
2. Keep blocked work and anything that cannot fit out of the current recommendation. Preserve it for later. Honor dependencies, earliest start, available resources and minimum session size when provided.
3. Recommend a feasible manual choice first. Otherwise consider approaching deadlines, user priority and weekly commitments at risk. Favor the current task when tied, then the oldest eligible item. Explain the deciding factor.
4. When work runs late, repair the affected part of the plan. Prefer fewer moves. Preserve prior manual choices. Show a short summary and allow Undo. If something cannot fit, show the shortfall.
5. Never silently cancel a commitment, change a goal or treat silence as completion. A fixed deadline that cannot be met needs a visible warning even when the task doesn't fit.

**Office hours** — Start Work and End Work are optional. At the expected finish, ask once whether work is done, extended or uncertain. For “not sure”, hold affected prompts and offer a later check-in. Accept a new *available from* time so commute and rest can be included without tracking location.

### Routines have different recovery rules

| Commitment | Example rule |
| --- | --- |
| Gym | Skip a missed occurrence and continue tomorrow. No recovery debt. |
| Data structures and algorithms (DSA) | Two-hour example target, sessions of at least 30 minutes. Recover missed minutes within the week first. |
| Learning in general | Default to limited recovery. Carry only what fits spare capacity and the user's cap. Expire the remainder after the configured window. |
| Contest or interview | Fixed time, indivisible. Never move automatically. |
| Meals, sleep and family | User-selected protected blocks. They take precedence over study targets. |

Splitting is independent of protection. Each routine can override frequency, preferred window, minimum session, recovery policy, carry limit and expiry. Keep presets simple. Offer skip, move, redistribute, shorten or ask where useful. Unfinished project work can remain a task without turning into recurring hours owed.

## 4. Reminders, time and encouragement

- **Bounded reminders.** Propose one prompt and up to two follow-ups after 10 and 30 minutes from the original reminder. Each activity can reduce or adjust the limits. Respect quiet hours and stop on acknowledgement. Critical items can stay visible without repeated alerts. Cancel stale alerts when schedules change.
- **Optional tracking.** Support reminder only, completion, timer, manual entry and check-ins per activity. A forgotten timer can be corrected or backdated. Flag unconfirmed time. Never count a timer and a manual correction twice.
- **Unknown duration.** Offer a configurable 30-minute working block. At the end, offer Done, Extend or Later. A shorter scheduled session never implies that the whole task was completed.
- **Goals.** Suggest editable milestones, then fit approved activities around availability. If a target is unrealistic, show the gap. Use confirmed sessions and completed milestones for progress. Skip detailed scorecards and compulsory reviews.

## 5. Worked example and acceptance test

Wednesday's planned DSA session runs from 6:30 to 8:30 pm. Dinner and family time start at 8:30. The only spare study windows this week are Saturday 9–10 am and Sunday 10–10:30 am. Sessions need at least 30 minutes. Use tonight first, then the earliest available weekend slot. The table stops before any next-week carry decision.

| Available from | Tonight | Saturday | Sunday | Unplaced this week |
| --- | ---: | ---: | ---: | ---: |
| 6:30 pm | 120 min | 0 | 0 | 0 |
| 7:30 pm | 60 min | 60 min | 0 | 0 |
| 8:00 pm | 30 min | 60 min | 30 min | 0 |
| 8:15 pm | 0 | 60 min | 30 min | 30 min |
| 8:30 pm, Saturday blocked | 0 | 0 | 30 min | 90 min |

Every row must account for all 120 minutes. No session may violate the minimum or overlap protected time. An unplaced minute is neither completed nor automatically added to next week's target.

## 6. Engineering direction

Start with one responsive web app, one deployable backend and one relational database. A reasonable stack for the first build is TypeScript with React, Java with Quarkus, and PostgreSQL. This is a proposal. Defer distributed infrastructure until measurements justify it.

- **Planner** — Given a schedule snapshot, constraints and the current time, return a proposed change, reasons and unplaced work. Keep it independent of UI, storage and language models. Begin with a deterministic baseline and compare alternatives on the same examples.
- **Changes** — Manual edits and assistant requests share validation. Check the plan version before applying changes. If a laptop and phone disagree, refresh the plan and re-evaluate. Undo must preserve unrelated subsequent edits.
- **Reminders** — Persist reminder jobs with occurrence IDs and revisions. Check freshness before dispatch. Suppress duplicate retries and stale notifications. Show when external delivery is unavailable. In-app reminders remain accessible.
- **Assistant** — Convert natural instructions into limited, typed actions. Clarify ambiguity. Apply permitted flexible changes with a receipt. Preview broad changes and require confirmation for protected ones. Core actions remain usable when AI is unavailable.

## 7. How we decide whether it helps

Start with personal use. Capture a thought in the middle of other work, act on a reminder and repair a late evening. Record a short observation when the planner is wrong, especially a missed alert, a suggestion that doesn’t fit or an unnecessary schedule change. Fix the recurring annoyance before adding another feature.

The following are proposed targets. Measure them on representative sessions without asking the user to keep a daily log.

| Question | How to check |
| --- | --- |
| Is capture faster than finding a sticky note? | Time a short entry from opening Quick Add to seeing it saved. Aim for five seconds or less. |
| Can I tell what to do next? | From opening Home, identify a suitable next action within three seconds. Record any override and why. |
| Am I spending less time managing the planner? | Sample time spent on corrections and administration. Aim for less than two minutes per day. |
| Does the scheduler protect my time? | Replay late finishes, partial completion and a full weekend. Check for overlaps, missing minutes and unauthorized changes. |

### What another engineer should be able to verify

Use synthetic schedules so the example can run locally without personal data, employer accounts or AI credentials. Give both planners the same input, priorities, available windows and hard constraints. Start with a full rebuild in priority order. Compare a local repair that preserves unaffected blocks.

For each run, report rule violations, missed deadlines, unplaced minutes, number of previously scheduled blocks moved and elapsed time. Reject invalid plans first. Compare important work placed before rewarding fewer moves. A planner that keeps the calendar still by dropping tasks has failed.

Include a small counterexample. If a 30-minute flexible reading block fills part of the only 60-minute window available for an urgent, indivisible task, moving the reading to a later free half-hour is worth the disruption. A repair algorithm that refuses this move should lose to the full rebuild.

Record the input, both outputs, runtime environment and one limitation alongside any measured result. A short local replay is enough for an independent review. Public hosting remains optional.
