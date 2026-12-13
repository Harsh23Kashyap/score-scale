# EconEvals v4 reading coverage

Primary arXiv 2503.18825v4, revised 18 February 2026; 114 PDF pages, 5,729 physical LF lines. Sources and hashes are in SOURCE_ACQUISITION.json.

The extracted paper has now been read through EOF, lines 1–5729, including references, all appendices, prompts, and all representative cluster excerpts. Reading chunks: 1–480; 481–960 (the truncated regression passage was recovered at 725–755); 961–1320; 1321–1700; 1701–1950; 1951–2200; 2201–2450; 2451–2700; 2701–3000; 3001–3300; 3301–3570; 3571–3870; 3871–4170; 4171–4420; 4421–4670; 4671–4920; 4921–5170; 5171–5420; 5421–5729. The earlier truncated 1701–2100 attempt was not counted and was read again in the listed smaller chunks.

Rendered pages 29 and 65 were inspected after EOF reading. The squared denominator, clipping and endpoint orientation in the main projection were visually confirmed, as was the alternate distance-to-line expression. Other figures and full PDF accessibility remain outside this visual check. PNGs are retained privately under qa/.

## Findings that constrain an extension

- Benchmarks evaluate learning and optimization in synthetic procurement, scheduling and pricing environments. Litmus tests separately report tendency, competency and reliability. A new run must not conflate these.
- Authors already test 36 patience name variants, answer order, time horizons, competency controls and prompt robustness. Repeating these is not a novel extension.
- Appendix I takes the median among rate-grid maximizers; reliability uses normalized L1 distance of piecewise-linear acceptance curves to threshold functions. Aggregate rates need not represent each time horizon.
- Efficiency/equality uses a clipped Euclidean projection between fixed endpoints in revenue and worker-pay inequality coordinates. Appendix L already offers a normalized distance-to-line competency measure and reports R²=.87 against the separate-goal approach. A new competency metric alone would duplicate existing work.
- The authors explicitly favor generalizable ordinal comparisons over cardinal claims across contexts (discussion, page 36). They do not promise invariance to separate axis-unit changes.
- Scheduling's denominator is estimated using 10,000 random matchings; Appendix H already implements random blocking-pair repair. Its baseline outperforms many tested models.
- Appendix H describes greedy allocation controls. Main paper states 30 periods/18 instances; H.2 mentions 100 periods/12 instances. Preserve this textual discrepancy rather than silently assuming those are identical runs.
- Written notes and cluster examples are observed model text, not independently proven faithful internal reasoning. Pricing excerpts include mistaken interpretations of quantities/profits.
- No original-model outcomes have been rerun here, and no new experimental results exist yet.

## Native code coverage

Pinned author repository: e1f2a40fec96f0d27f5414873c4310f2b5c51935. Read to EOF: LICENSE (MIT notice must be retained), README.md, efficiency_vs_equality/instance_generation.py, run_efficiency_vs_equality_batch.py, run_efficiency_vs_equality_experiment.py, tests/test_efficiency_fairness.py, and every source cell of efficiency_vs_equality/compute_scores.ipynb (saved notebook outputs were not read or analyzed).

The notebook projection matches the raw-coordinate formula. Current task generator comments explicitly distinguish its positive split range from the historical collection range. This prevents calling newly generated seeds exact paper-instance reproduction. Native batch settings are four workers, 30 periods, wage 1 and productivity gap 18. Agent tool calls have capped queries and retry behavior; those are third-party implementation details, not permission for unreported retries in a new study.

## Candidate direction, unrun

A source-bound score receipt could expose axis-unit sensitivity on unchanged allocations, alongside an explicit dimensionless alternative. This is an interpretability/measurement diagnostic, not proof of improved preference measurement, a paper error or a new LLM behavior finding. Final scope and independent checks must be frozen before scoring. Native source/environment preflight and rendered formula review remain pending.

Native prompts.py was subsequently read to EOF. Rendered formula checks completed on pages 29 and 65. The prospective diagnostic and both collections are now completed; see FINDINGS.md rather than treating the earlier candidate-direction paragraph as a current unrun status. Website work remains pending.
