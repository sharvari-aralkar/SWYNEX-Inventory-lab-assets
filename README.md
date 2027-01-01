# Task 01: Inventory lab assets

Simulated practice audit. All data is fictional and synthetic.

## Goal
Produce an asset register containing only the assets present in the supplied data.

## Tools
Python 3 (standard library only).

## Folders
- `input/`: original files, unchanged
- `scripts/`: register builder and test runner
- `output/asset_register.csv`: the deliverable
- `tests/`: synthetic invalid inputs created for T02 and T03
- `evidence/`: log of each test run
- `validation-results.csv`: completed validation template

## Steps to reproduce
From this folder run `python scripts/run_tests.py`. It rebuilds the register and reruns all three tests.

## Original-to-output workflow
1. Read `practice-data.csv` (24 records, 6 fields) without editing it.
2. Check header, blank values and the constraints below. Any failure stops the run.
3. Group records by `asset`.
4. Write one row per asset: LAB-01, LAB-02, LAB-03.

## Assumptions (mine, not stated in the brief)
- Asset IDs look like `LAB-` followed by two digits.
- Severity is low, medium or high; decision is allow, deny or review (the values seen in the data).
- `event_id` is unique.
- The data is an event log, so each distinct `asset` value is treated as one asset.

## Decisions
- Missing owners are written as NOT SUPPLIED, so the gap is visible and nothing is invented.
- The register has one row per asset, with source event IDs so each count can be traced.
- Invalid input stops the whole run instead of skipping rows, so problems are not hidden.
- Test inputs are kept apart from the supplied data and labelled synthetic.

## Limitations
- The supplied data has no owner field, so every owner is recorded as NOT SUPPLIED. No owner was invented.
- `services_seen` lists services appearing in events; it does not prove what an asset is used for.
- The register covers only assets that appear in at least one event.
- `service` and `event_type` values are not restricted to a list.
- T02 tests a blank asset value, not a completely empty file.
