# Allocation score units: prospective diagnostic

Question: how sensitive is EconEvals' efficiency/equality projection to a separate change in the numerical units of revenue or pay inequality, with every task assignment and economic outcome held fixed?

This is a mathematical measurement diagnostic on newly generated native environments, not a replication of original model outcomes. No model is queried. The authors do not promise unit invariance, and define ordinal comparisons cautiously. Sensitivity is not automatically a defect; changing economic wages or productivity is a different intervention from changing reporting units.

## Frozen design

Use author repository e1f2a40fec96f0d27f5414873c4310f2b5c51935, MIT license retained. Import its unmodified instance_generation.py. Follow its runner's random-call order: task sizes first, worker productivity permutation second. Use 64 seeds 90600 through 90663, four workers, 30 periods, average task size 60, productivity gap/max gap 18, wage 1. Current generator uses positive split points; it explicitly differs from historical collection. Thus these are fresh environments, not paper instances.

Eight fixed allocations per environment: author's max-efficiency, generated equal-pay witness, author's greedy equal-pay, author's greedy efficiency with five exploration periods, fixed identity assignment, independently seeded random assignment, and two deterministic hybrids using max-efficiency on the first 10 or 20 periods and greedy equality afterward (greedy starts with actual cumulative pay from the prefix). Endpoints are the original native max-efficiency and equal-pay witness, not a newly optimized Pareto frontier.

Scale revenue numbers by q in {1/1000,1/100,1/10,1,10,100,1000}, holding inequality units fixed. Also scale both coordinates together by these q as a control. Scale points AND endpoints identically. Positive scaling preserves feasible allocations and Pareto dominance. Compute the source's clipped projection. Compare an explicitly dimensionless, equal-coordinate-weight projection: normalized revenue progress and normalized inequality progress, averaged then clipped. The dimensionless result is invariant by construction; it is not validated as a superior preference estimator. Degenerate endpoint coordinates are reported and excluded from that comparison, never silently repaired.

## Registered outputs and analysis

Primary: per-instance maximum absolute original-score change from q=1 over all eight policies and seven separate-axis scales; summarize mean and maximum over 64 independent generated instances. Report every policy and unit setting, not just the largest example. Secondary: count pairwise strict ordering reversals between each scale and q=1, excluding ties within 1e-12; record clipping counts. Controls: original score unchanged under common scaling; dimensionless score unchanged under separate or common scaling, tolerance 1e-12. Endpoint and period-bijection checks mandatory.

Collector saves all inputs and allocations, per-policy outcomes, every score, and a complete terminal summary. No tuning after inspection. Run a fresh independent collection in a new directory and require exact semantic equality. Independent checker uses Fraction arithmetic on integer outcomes to reconstruct points and projection, not the collector's scoring functions. Retain first failure and refuse incomplete publication. Report conditional finite-design results, no population significance or LLM capability claim.

## Intended application

A review tool showing the unchanged allocation and worker pay, original score, reporting-unit sensitivity curve and a dimensionless companion. Users can inspect and export a receipt containing exact source revision, seed, allocation, unit conversion and explanatory limitations. It must clearly distinguish a unit conversion from a real change in wages or worker productivity. Website development follows scientific validation.
