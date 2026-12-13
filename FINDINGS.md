# Same allocation, different score units

## What was tested

EconEvals' efficiency/equality litmus test projects an allocation's company revenue and worker-pay inequality onto the line between two reference allocations. This diagnostic keeps every allocation fixed and changes only the numerical reporting unit of revenue. It uses the authors' native generator at pinned revision e1f2a40fec96f0d27f5414873c4310f2b5c51935, with fresh, prospectively selected seeds.

The protocol, collector and independent checker were committed at f6c4732 before collection. The full 114-page paper text was read; the principal formulas on pages 29 and 65 were also inspected in rendered PDF images. This is a measurement diagnostic, not a fresh observation of any language model's behavior.

## Finite-design result

- 64 generated environments, 512 fixed policy allocations, seven revenue-unit factors from 0.001 to 1,000.
- For each environment, take the largest absolute original-score change from its unit-factor-1 baseline across all eight policies and seven factors. The mean of these 64 maxima is **0.2035144282** (20.3514 percentage points); the largest is **0.4313723877** (43.1372 points). These are maxima over the registered sweep, not average changes across ordinary choices of reporting units.
- **261 strict pair/scale ordering reversals** occur over 64 × 28 policy pairs × seven factors = 12,544 comparisons. This is a count of comparisons; a policy pair can contribute at several factors. It is not 261 different environments or observed models.
- Both-coordinate scaling leaves the original scores unchanged within 1e-12. The proposed dimensionless companion is invariant to separate-axis changes by construction. All 64 environments have nondegenerate endpoints.
- **1,311 of 7,168 computed scores require strict clipping** of an out-of-range raw projection. Separately, 3,103 scores lie at a boundary, including genuine endpoint values. Those counts must not be conflated.

## Why the units matter

Write normalized revenue progress as a and normalized inequality progress as b, both measured from the equal-pay reference toward the efficient reference. Before clipping, the raw-coordinate projection is a weighted average of a and b, with weights proportional to the squared coordinate gaps between the references. Changing just the revenue reporting units changes that weighting, while the task assignment, revenue in economic terms, worker pay and Pareto ordering remain fixed.

The companion index is clip((a+b)/2). Its equal weighting is an explicit convention. Unit invariance alone does not show that it measures real preferences more accurately, that equal weighting is appropriate, or that the original score is wrong. The paper does not promise separate-axis unit invariance and explicitly limits cardinal interpretation across contexts. At the original fixed units, its score is a defined, reproducible statistic.

## Independent validation

The collector uses the unmodified native generator and allocation outcome functions. A separate checker imports none of the collector: it reconstructs every worker-pay total and revenue from all saved assignments; verifies period bijections and efficient endpoints using the rearrangement inequality; and computes **7,168 projections with exact Fraction arithmetic**. Its values agree with the floating collector within 1e-12, including all strict clipping flags and pairwise reversals.

A fresh second collection and independent check both passed. All **65 first/fresh JSON files are byte-identical**. Their hashes are in results/reproduction-proof.json. The two collections are repeats of the same frozen finite design, not independent new experimental samples.

## Limits and practical application

The current native task generator explicitly differs from the historical paper collection in its allowed split points. These are new native environments, not exact original instances. The fixed policies include hindsight/reference and authored hybrid controls; they are not model decisions, and no model ranking is established here. There is no funding, advising, real-world deployment or original-author endorsement claim.

The implemented score receipt shows the unchanged allocation and worker earnings alongside the original score, reporting-unit sweep and dimensionless companion. Its purpose is to make an evaluation convention inspectable before someone interprets a score as a preference. The interactive website has been published with native interaction checks and actual artifact/committed/hosted byte verification. Manual accessibility and performance-report gaps remain documented separately; publication does not establish full accessibility coverage.

## Reproduce

Python 3 with NumPy 2.4.4 was used. Acquire the pinned author repository into upstream/ before checking frozen hashes. Preserve its MIT license for copied code. Run python3 collect.py into a previously nonexistent output directory, then python3 check.py against that directory. The collector refuses existing directories, validates frozen source hashes first, and creates summary.json only after all 64 environments complete. See PROTOCOL.md and FREEZE.json for the full scope.
