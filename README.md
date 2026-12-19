# ScheduleWitness

What time was North Hall scheduled to open on June 10, according to the notices available on June 8? ScheduleWitness answers questions with two dates: the day a schedule applies and the cutoff for what the reader could have known. Each result includes the notices behind it.

## Replay the North Hall schedule

From the repository root, run the bundled [corpus](example.json) and [query](query.json) with Python 3.12 or 3.13:

```sh
python3 app.py example.json query.json
```

The sample returns `answered`, a time of `11:00` and office notice `A2`. Change only `known` in the query and the same June 10 schedule tells a different story.

| Knowledge cutoff | Result | Evidence |
| --- | --- | --- |
| June 1, 2026 | `answered` · 09:00 | Office notice `A1` |
| June 8, 2026 | `answered` · 11:00 | Office correction `A2` supersedes `A1` |
| June 9, 2026 | `conflict` · no single answer | Office `A2` says 11:00 and facilities `B1` says 10:00 |

## Write a query

```json
{"topic": "north hall", "day": "2026-06-10", "known": "2026-06-08"}
```

Each notice supplies a unique `id`, a publishing `series`, a `topic`, a `value`, effective dates `start` and `end`, and a `published` date. Use ISO dates. A notice qualifies when `start <= day < end` and `published <= known`.

The [engine](engine.py) keeps the newest qualifying publication within each series and normalized topic, including all ties on the same publication date. A latest notice with a missing or null value supplies no answer and still supersedes the older notice. Independent series can corroborate or contradict each other.

Every query token must match the notice topic. The [matcher](matching.py) handles case, direction aliases such as `northern` → `north`, and unique spelling variants. A broad term such as `hall` can select multiple venues, so include the venue name when it matters.

## Interpret and test the result

`answered` means all matching, usable notices give one value. `conflict` retains the incompatible evidence and returns a null answer. `insufficient` returns a null answer and an empty evidence list.

```sh
python3 -m unittest discover -s tests -v
python3 evaluate.py
```

The [tests](tests/test_engine.py) cover corrections, publication cutoffs, conflicts and the exclusive end date. The evaluation replays [labeled queries](evaluation.json) against the synthetic notices. The CLI, tests and evaluation use only the Python standard library.

---

## Architecture & Repository Map

```mermaid
flowchart TD
    root["ScheduleWitness"]
    root --> n0["tests/ (3 files): Automated tests"]
    root --> n1["app.py: Application entrypoint"]
    root --> n2["engine.py: Python source module"]
    root --> n3["evaluate.py: Python source module"]
    root --> n4["evaluation.json: Structured JSON data / confi"]
    root --> n5["example.json: Structured JSON data / confi"]
```
