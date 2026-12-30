# Dayforth · Release plan

[README](../README.md) · [Product blueprint](BLUEPRINT.md)

**Current stage** — The [command-line planner](../planner.py) allocates one activity across free windows. The [tests](../test_planner.py) cover all five worked schedules and compare 1,250 small inputs against exhaustive search. The app, reminders and multi-activity planning are upcoming.

**Definition of done** — I can depend on the planner in my own routine, explain its trade-offs and let another engineer reproduce the important behavior with sample data. A public service is optional.

**Working rule** — Finish one useful change, use it, fix what gets in the way and only then decide whether to expand it. Stop at a useful version if the next one no longer solves a real problem.

## Start here · Save one thought

**First issue** — Save a one-line thought and find it after refresh.

- [ ] On a phone-sized screen, type “Explore interval scheduling” and press Enter or Save.
- [ ] Persist it locally. Show one editable Inbox entry after reload. Ignore blank input and duplicate submissions from the same save.
- [ ] Keep the draft on a failed save and offer Retry.
- [ ] Add one persistence test and one browser test. Record the steps to reproduce both.

**Stop condition** — A real thought survives closing and reopening the browser. No sign-in, calendar, external API or model is needed to demonstrate this first change.

## v0.1 · Replace the sticky note

**Outcome** — Capture a thought, receive a reminder and see one useful next action on one device.

- [ ] Add Work and Personal lists, Inbox and Someday. Use a time picker and recognize a clear expression like “tomorrow at 7 pm”. Keep ambiguous text intact and ask before setting an uncertain reminder.
- [ ] Show Now, a short reason, up to three upcoming items and an expandable day. Favor a feasible manual choice, then approaching deadlines, explicit priority and age. Hide completed items, Inbox, Someday and tasks whose start time has not arrived.
- [ ] Add Done, Snooze, Pick another, Edit and Undo. Recalculate the recommendation after changes.
- [ ] Start with in-app reminders. Show when closed-app alerts are unavailable. Apply a follow-up limit and cancel stale alerts after a change. Store the assistant name as a preference, default to Bud and provide Rename and Reset. No AI dependency.

**Demo** — Save “Call Dad tomorrow at 7 pm”, move it to 7:30 and refresh. With the app open, only the new reminder appears. Complete it and see the next action. Test both times using a controllable clock. Keep existing reminders for important commitments while validating delivery.

**Evidence** — A short walkthrough, one example of a wrong recommendation and the test that prevents it from returning. If no failure has surfaced, record the edge case tested.

## v0.2 · Handle a late workday

**Outcome** — Change availability once and receive a workable evening plan.

- [ ] Protect locked commitments, meals, family time and sleep. Add flexible blocks, minimum sessions, splitting and simple gym and DSA presets. Skip missed gym sessions. Redistribute DSA within the week.
- [ ] Add optional Start Work, End Work and an end-of-work check-in. Let the user set “available from” to account for commute and rest. Show an alternative action for a short gap.
- [ ] Build a deterministic scheduling baseline. Add a second strategy that revises affected blocks. Explain which items moved and preserve unplaced work. Update reminders and support Undo.
- [ ] Add a day and week view with drag, resize and equivalent keyboard or touch controls once the planner passes the timing tests.

**Demo** — Replay the blueprint’s Wednesday example. Compare a 7:30 finish with an 8:15 finish. Protect Saturday and rerun it. The planner must leave dinner intact and account for every minute. Test the reading-block counterexample as well.

**Evidence** — Save a synthetic input, expected outputs and one command that replays both strategies. Document one trade-off. Keep the simpler implementation if the added complexity brings no measurable benefit.

## v0.3 · Make it dependable on phone and laptop

**Outcome** — A private build works across my devices and handles interruptions without increasing administration.

- [ ] Add private sign-in and server persistence before remote access. Import local entries once. Verify account isolation, retry safety and conflict handling when both devices edit the same task. Sync the assistant name and tone preferences.
- [ ] Support installation where available and opt-in web push on tested devices. Add a test notification, a visible delivery state, quiet hours and configurable follow-up limits. Use reminder revisions to suppress stale work.
- [ ] Add per-routine recovery limits, expiry, optional timeboxes and manual corrections. Introduce optional trackers, work hierarchies and editable goals only as personal use calls for them.

**Demo** — Create a reminder on the phone, change it on the laptop and verify the new alert with the app closed on a supported device. Simulate a retry. Correct a 75-minute session against a 120-minute target. Only 45 minutes remain. Two overloaded weeks must never create unlimited debt.

**Evidence** — List the actual devices tested, observed delivery limitations, a sync conflict and how it was resolved. Include a check for renaming Bud on one device and resetting it on the other.

## v0.4 · Talk to Bud

**Outcome** — Use plain language for changes that take too many manual steps. The entire manual workflow remains available.

- [ ] Start with reminder edits, schedule changes and “what fits now?”. Add goal breakdown and summaries after validating the first three actions.
- [ ] Translate requests into typed proposals and run them through the same validation as manual changes. Ask about ambiguity and protected time. Preview broad changes. Record changes so they can be undone.
- [ ] Use the chosen assistant name consistently. Default to a supportive friend. Keep direct accountability opt-in, respect quiet hours and let the user disable encouragement. Keep Work information out of model requests by default.

**Demo** — “I’m free at 7:30. Keep dinner and family time as planned.” Compare the resulting plan with the manual path. Try an impossible request, a quiet-hours reminder, an ambiguous time and an unavailable model. Check that no unauthorized change occurs.

**Evidence** — Keep a compact set of sample instructions with expected actions. Report incorrect actions, unnecessary questions and actual latency or cost when measured.

## v1.0 · A reliable personal tool with reproducible evidence

**Outcome** — Use Dayforth on ordinary and disrupted days without a second system to maintain. Another engineer can evaluate the core behavior locally.

- [ ] Verify data export and recovery from a backup. Test time-zone changes, stale edits, delivery retries, offline failures and undo. Resolve lost tasks and unwanted moves first.
- [ ] Prepare a sample-data walkthrough, local setup instructions, automated tests and a short design decision covering the alternatives and what failed.
- [ ] Compare the two scheduling strategies on identical inputs. Report violations, missed deadlines, unplaced minutes, unrelated changes and runtime with the sample size, environment and limitations.
- [ ] Update the README with actual capabilities, a small example and measured results. Keep personal schedules, employer data and credentials out of demonstrations.

**Finish here if the tool solves the problem.** A local demo, a recording or an optional source release can show the engineering without running a public service. Decide separately what to publish.

## Revisit only when needed

Native apps, widgets, voice and additional personalization need a concrete use case. A public pilot would need separate privacy, security and support decisions. Workplace integrations and location tracking remain outside the plan.
