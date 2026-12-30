# Registry: frozen strategies

A strategy is frozen when its file in `strategies/` is committed and
pushed and it has a row here. `data.py` reads this table: only a listed
strategy, unchanged since the commit named here, may load data past the
seal (see CHARTER.md, "Fixed by Phil", 3–4). Rows are never edited
except to fill in test results; a changed rule is a new row.

`runs` is the total count of rows in `research_runs.csv` when the
strategy was frozen. `data` is the SPY hash from `data/manifest.json`.

| id | frozen | file | commit | data | runs | rule | sealed test | old test |
|---|---|---|---|---|---|---|---|---|
