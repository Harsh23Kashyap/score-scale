# Score Scale

Keep the allocation fixed. Inspect how its efficiency/equality score depends on the numerical reporting units.

This is a bounded measurement diagnostic alongside [EconEvals](https://arxiv.org/abs/2503.18825v4), by Sara Fish, Julia Shephard, Minkai Li, Ran Shorrer and Yannai A. Gonczarowski. It is not a replication of original model behavior, and no model is queried. The dimensionless companion is an explicit convention, not a validated improvement in preference estimation.

The frozen design uses 64 new native environments and eight fixed allocations per environment. Seven revenue-unit conversions produce a mean per-environment maximum score change of 20.3514 percentage points, with a largest change of 43.1372 points. Common-axis conversion preserves the original score. Full limits and exact counts are in [FINDINGS.md](FINDINGS.md).

[Website](https://harsh23kashyap.github.io/score-scale/) · [Protocol](PROTOCOL.md) · [Reading coverage](PAPER_READ_LEDGER.md) · [Independent checker](check.py)

## Verify the saved evidence

Python 3.12+ and Node 24+:

```sh
python3 verify_release.py
node test_browser_model.mjs
python3 -m http.server 4613 --directory website
```

The public source snapshot contains the minimal frozen native generator, license and notebook needed for integrity checks. The full author repository is at revision e1f2a40fec96f0d27f5414873c4310f2b5c51935. Its MIT notice is preserved in upstream/LICENSE. Native code is unchanged.

To regenerate, NumPy 2.4.4 is required. Run `python3 collect.py results/new-collection` into a nonexistent directory, then `python3 check.py results/new-collection`. The original two collections are retained and must not be overwritten. Their 65 JSON files agree byte for byte.

## Application

Select a generated environment and a saved allocation. Change only the reporting factor, compare both-axis scaling, inspect worker pay and 30-period assignments, and export a JSON receipt. Reviewer notes are local browser data and do not edit the study. The page loads one saved environment at a time; it does not contact a model service.

Historical paper task generation and the current native generator differ in the allowed split points. These are newly generated native environments, not the paper's original instances. Reference/hybrid policies are mathematical controls, not observed model choices. Scientific inputs and raw outputs are kept separate from the presentation layer.
