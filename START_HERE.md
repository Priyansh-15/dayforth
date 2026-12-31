# Save one thought before planning a week

[Dayforth](README.md) · [Architecture](ARCHITECTURE.md) · [Release plan](docs/ROADMAP.md)

**Next change** — On a phone, save “Explore interval scheduling”, close the tab and find one editable item after reopening. A thought with no date belongs in the Inbox. It must not reserve a time slot.

## Check the scheduling model

Run from the repository root with Python 3.10 or newer.

```sh
python3 -m unittest -v
python3 planner.py --target 75 --windows 60 30
```

The result must be 45 minutes tonight and 30 on Saturday. Keep [the five schedules](test_planner.py) as acceptance examples. The current Python model allocates one activity. The first user-facing change concerns storage and capture only.

## First pull request

1. Add a small React and TypeScript app under `web/`. Pin dependencies and document the local run and test commands. Begin with one labelled input, Save and an editable Inbox list.
2. Define a storage interface in `web/src/inbox/store.ts`. Give the draft a stable ID before writing. Use a local IndexedDB transaction keyed by that ID. Clear the draft only after commit. A subsequent intentional entry can have the same text and a different ID.
3. Add tests for the store with a failing adapter. Add a browser test that submits with Enter and immediately taps Save, reloads, edits the item and reopens the page.
4. Check the flow at 360 px and desktop width. Use keyboard-only navigation and a touch target. Announce save failures and keep Retry reachable.

| Scenario | Pass condition |
| --- | --- |
| Blank or whitespace only | No record |
| Enter followed by Save on the same draft | One record, including after reload |
| Storage rejected, then retried | Text retained, one successful write |
| An idea has no time or duration | No alert or scheduled block |
| Two intentional saves with the same words | Both entries survive |

**Exit** when a real browser passes the table offline after initial load and the Python suite remains green. Demonstrate with fictional data. The next step is a single in-app reminder whose old time stops firing after an edit. See [v0.1 and the following milestones](docs/ROADMAP.md).
