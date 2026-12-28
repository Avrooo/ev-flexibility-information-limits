# Experimental protocol and implementation notes

## Motivation and observed scaling

In the prior validation (see validation.csv), an average 315.29 of 715 answers per five-EV group were forced by previous reports and constraints. The count fell to 31.67 for 20 and zero for 50. More heterogeneous hinges can fill in zero second differences and loosen the bounds. This empirical pattern is not a monotonic theorem about group size. The new data reproduced it. The prior benchmark also used a simple mixed-difference compressor that a generic entropy coder can substantially strengthen.

## Encoding method

Rows for all pairs are ordered by gap length, then hull size, then position. The mixed endpoint difference deletes the two outer slots. It is nonnegative by supermodularity, and repeating the same hull and gap length predicts it exactly on a flat fleet. This suggests using the previous such difference on a variable fleet. In codec27.py the prediction is clipped to feasible bounds. A reversible signed error map and adaptive integer asymmetric numeral coding encode residuals. Other modes encode lower endpoint offsets with an upper endpoint marker and adaptive bit-length histograms. The sender tries four modes, including contexts based on presence of a previous matching hull and on feasible range width. The decoder infers each context from previous answers and shared reports. One byte selects method and mode, with a distinct tag range on the tested sizes. The arbitrary precision reference implementation is for checking bytes, not production speed. Details of the old methods are in IEEE26_notes.md.

The upgraded baseline is the smallest per-group payload among earlier direct, prefix, static and mixed methods and the same four entropy modes applied to mixed differences and static interval bounds. The proposed method takes the smaller of the older adaptive codec and conditional entropy coding. Both alternatives are checked by reconstructing the whole menu. No claim about all possible encoders. The method exposes no extra payload information beyond the authorized aggregates, but these can reveal personal information. Real-valued linear query complexity and packet size answer different questions.

## Fresh validation

ACN-Data from https://ev.caltech.edu/dataset and https://github.com/tongxin-li/ACN-Data-Static . Cite the ACN-Data authors in any paper. Next 600 entries of the seeded JPL time-series sample after reserving the first 390 for IEEE26, all downloaded and hash checked. 375 passed basic screens, 353 eligible for quarter-hour windows. Zero hash overlap with development profiles. The codec was fixed before evaluating this batch. Historical pilot times voltage approximates capacity and peak delivered energy proxies demand. Groups align different dates by time after plug-in. Each group size uses nonoverlapping sessions within size, with reuse across sizes. These are synthetic groups of recorded sessions, not synchronous fleets or independent network deployments. Each menu is 715 alternative pairs over 12 interior quarters. Bytes exclude existing aggregate interval reports and transport headers. No new field privacy, speed or cost result.

EVs | Groups | Forced | Strong aggregate bytes | Proposed bytes | Reduction | Individual clipped bytes
---|---|---|---|---|---|---
5 |70|360.29|493.71|228.37|53.74%|76.11
20|17|19.53|982.41|877.59|10.67%|301.71
50|7|0|1122.29|1105.86|1.46%|678.71
100|3|0|1195.33|1179.67|1.31%|1293.00
200|1|0|1256.00|1247.00|0.72%|2552.00

97 wins and one tie, 70,070 paired answers decoded correctly. Savings are ratios of sums. Large groups have little independent support. Smaller profile messages at 5–50 EVs imply extra disclosure.

## Reproduction

Use Python 3.12 and requirements.txt. Run python counts.py, python rank27.py and optionally python modular.py. rank27.py compares the proposed matrix dimension with a direct construction from all hinge knots on the tested menu, intervals and complements using exact integer rank. The modular check is supplementary. The common case uses one shared dip. The simultaneous case uses two dips in the interior. The tiny drift finite check uses powers of two, distinct from the linear ramp proved analytically.

Run python codec27.py unseen caltech jpl for previous development groups, python codec27.py fresh for the new test, then python report27.py. Output fields in stats after site and size are group count, forced, old comparator, old adaptive, strengthened comparator, new adaptive, clipped profiles, percent reduction, wins and losses. The included CSVs suffice. To rebuild fresh.csv from upstream run download.py then real.py inside fresh and copy its profiles.csv to fresh.csv in the top directory. No raw data included.

## Related work and limits of the search

- Mukhi, Loho and Abate, https://arxiv.org/abs/2503.23458 . Generalized polymatroids establish exact aggregation. Here the additional question is which aggregate answers are linearly independent after interval reports.
- Wen et al., https://doi.org/10.1109/TSG.2022.3179998 . The interval hierarchy itself is established.
- https://arxiv.org/abs/2511.11191 . Submodular optimization and cut generation address a dispatch objective. Complete reusable paired reports have a different requirement.
- ACTSD, https://www.sciencedirect.com/science/article/pii/S0020025526006419 . The accessible sections emphasize correlations across dimensions and adaptive encoding. That motivated grouping by geometry and comparing against equally adaptive alternatives. The implementation here does not reproduce ACTSD.
- Duda, https://arxiv.org/abs/1311.2540 . Asymmetric numeral systems are existing compression machinery.
- Bong et al., https://doi.org/10.1109/ISGTEurope64741.2025.11305531 . Full text unavailable in the search. No matching rank theorem found in this targeted review. No priority guarantee.
