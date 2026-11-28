# ScheduleWitness

Query what a schedule said for an effective date using only notices published by a separate knowledge cutoff. Within each series and topic, the latest applicable publication wins. Same-date ties and disagreements between independent series retain all evidence. Effective intervals include the start and exclude the end. Topic lookup requires every query token to occur in the topic. Use specific topics to avoid matching multiple venues.

## Run locally

From this directory with Python 3.12 or 3.13:

```sh
python3 app.py example.json query.json
python3 -m unittest discover -s tests -v
```

Edit example.json to supply records and query.json to ask a different question. Output is deterministic JSON with source identifiers. The demo uses synthetic records and structured answer generation. No external model, API key, or packages are required.

The matcher folds case, tokenizes whitespace, maps northern/southern to north/south and accepts unique single-edit matches for tokens of at least three characters. A unique prefix of four or more characters may omit up to two trailing characters. A null or absent value in the latest applicable notice supplies no answer and does not revive a superseded notice.
