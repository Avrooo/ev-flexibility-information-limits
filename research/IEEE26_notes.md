# Earlier aggregate codec: technical notes

The earlier implementation is retained in `old.py` as a comparator and coding option for the final replay. Use the root README for executable instructions for the final manuscript.

## What was measured

The service window consists of 12 interior quarter hours, beginning 15 minutes after plug-in. The 715 alternatives are all pairs of nonempty disjoint windows separated by at least one slot. Given exact single-window lower and upper reports, the additional quantity is the integer Wh joint floor for each alternative. The receiver can test separate energy ceilings against the individual floors and their sum against the joint floor. This is an independent charge-only model with fixed demands, divisible charging and no shared network limits. It screens alternative commitments, one at a time.

## Codec and proof

Write L(S) for the aggregate minimum, the sum of positive parts of capacity on S minus full-session slack. Each increment in a given slot is nondecreasing as the underlying set grows. Thus L(X union Y)+L(X intersection Y)>=L(X)+L(Y). The receiver initializes all intervals, including the empty set, and orders the pairs by increasing gap length, then hull length and lexicographic order. Every inequality with three known terms bounds the last one. Intersect those bounds with the initial ones. With gap G and hull H, the initial lower bound is max(L(A)+L(B),L(H)-U(G)), and the upper bound is L(H)-L(G). At every step the true value lies in this range by supermodularity and additivity of each feasible schedule over disjoint sets. The decoder repeats exactly the same computation. Induction therefore gives lossless reconstruction.

The first coding variant skips singletons of the feasible integer range, uses one or two bits at its ends and an offset in the interior. The second variant represents the offset above the lower endpoint in at most the bit width of the largest mixed difference. Indeed removing the first and last slots separately yields two already known sets. Their intersection is also known. The resulting supermodular lower bound gives exactly that mixed difference as the residual before tightening. The width is thus sufficient. The shorter of the variants and the mixed-difference baseline is sent, using disjoint one-byte format tags. The tag includes the width where needed. See aggregate.py for the exact packet and round-trip assertions.

### Information disclosure

For fixed public menu, software and shared interval reports, the selected packet depends only on the 715 joint floors. For two fleets producing the same reports and floors the bytes are identical, including the selector, width and length. Conversely the decoder recovers all joint floors. This proves no extra disclosure relative to releasing the exact reports and floors, for the payload alone. It does not prevent inference from those aggregates. In a one-EV fleet, for example, a singleton floor may reveal mandatory charging. No differential privacy, encryption, runtime side-channel protection or data minimization across repeated reports is established.

### Comparison

best is the per-group minimum of direct (multiple representations), prefix with corrections, static interval-only coding and mixed second differences using the same integer compressor. This optimistic comparator gets its selection for free. The adaptive encoder can fall back to mixed only. full and clipped send individual profiles and allow more disclosure. These are separate comparisons. Bytes exclude shared initial reports, transport headers and authentication. No speed or universal superiority claim. aggregate is the first variant alone, capped is the second, adaptive is the final result. forced counts cases with equal lower and upper endpoints before coding. savings use ratios of sums. An early experiment on both sites motivated adding the width cap. Only unseen is a post-design evaluation.

### Data and limitations

Source https://github.com/tongxin-li/ACN-Data-Static and https://ev.caltech.edu/dataset . Cite ACN-Data in any publication. The JPL subtree was sampled in a fixed random order, 2019–2020 filenames over 30000 compressed bytes. First 240 records were used for development, then the next 150 were reserved for a new run with the codec fixed. See sample_jpl.py and hold/sample_jpl.py. For optional raw rebuild, run download.py then real.py in each of the two directories with their own manifests. Copy profiles.csv to jpl.csv or unseen.csv as appropriate. Raw data are not distributed. Caltech is the prior IEEE25 derived development sample. In real.py, Actual Pilot times voltage integrated with left endpoint hold and cumulative rounding proxies available energy. Peak recorded cumulative energy proxies request. Historical commands can reflect control decisions and do not measure intrinsic EV rate limits. File size, data quality and duration filters introduce selection. Synthetic groups align sessions relative to plug-in across dates. Disjoint groups do not reuse sessions within a site, split and size. Across sizes they overlap. The 30 resamples per size are sensitivity checks rather than independent replications. The two campuses use the same data infrastructure. No live grid experiment was performed.

## Frozen JPL replay

Of 150 fresh JPL files, 84 passed initial screens and 74 qualified for quarter-hour groups. All 108 synthetic groups including 90 resamples decoded exactly on all 715 pairs. The 18 disjoint-within-size groups yielded the following means in bytes.

EVs | Groups | Best tested aggregate | Adaptive | Clipped individual | Savings vs aggregate
---|---|---|---|---|---
5 | 14 | 702.00 | 299.14 | 71.71 | 57.39%
20 | 3 | 1103.67 | 916.00 | 276.33 | 17.00%
50 | 1 | 1163 | 1128 | 689 | 3.01%

All 18 beat the aggregate comparator. The modest large-group result rests on a single disjoint group. There was no fresh 100-EV test. The original 240 JPL records gave 141 qualifying sessions. The Caltech development set in this audit has 171. Total used across the three splits is 386 qualifying session files.
