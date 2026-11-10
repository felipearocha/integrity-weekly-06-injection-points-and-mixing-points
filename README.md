# Injection points and mixing points

[![CI](https://github.com/felipearocha/integrity-weekly-06-injection-points-and-mixing-points/actions/workflows/ci.yml/badge.svg)](https://github.com/felipearocha/integrity-weekly-06-injection-points-and-mixing-points/actions/workflows/ci.yml)

Week of 2027-01-04 to 2027-01-08. Working notes on one integrity engineering problem: the posts, the code behind the numbers, and tests that hold the code to a hand calculation.

## Run it

```
pip install -r requirements-dev.txt
pytest -q
python code/grid_minimum.py
```

Python 3.11 or newer.

## Code

| File | What it computes |
|---|---|
| [`code/grid_minimum.py`](code/grid_minimum.py) | Remaining life at an injection point: one spot reading against a UT grid. |

Each script states its basis in the docstring, runs on synthetic data, and checks its own result against a hand calculation. The tests also confirm the printed output is the one published.

## Posts

| Day | Post | Format |
|---|---|---|
| Monday | [The Injection Point Is a Design, Not a Location](posts/186_quill_replaced_by_a_branch.md) | text-only |
| Tuesday | [The P&ID Finds the Injection Point. The Isometric Sets Its Limits.](posts/187_tie_in_found_limits_missing.md) | single image |
| Wednesday | [Two Clean Streams, One Corroding Tee](posts/188_two_clean_streams_one_tee.md) | single image |
| Thursday | [One Reading Said 96 Years. The Grid Said 3.6.](posts/189_spot_reading_vs_grid.md) | single image |
| Friday | [37 Tees on the P&IDs. Which Ones Get Their Own Circuit?](posts/190_which_tees_get_a_circuit.md) | single image |

## Scope and limits

- All data and drawings are synthetic. No plant, tag or operating data from any facility.
- The code is a worked example for engineers, not a certified calculation. Confirm every requirement against the edition of the standard that governs your equipment.
- Short quotations from standards are identified with their section. Standards are the property of their publishers and are not reproduced here.

## License

MIT for the code. See [LICENSE](LICENSE).
