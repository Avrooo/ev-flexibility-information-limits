# A profile-dependent information bound for two-window EV commitments

Candidate theorem, 27 December 2026. A self-audit with computational checks. No external referee has verified this result.

## Model

Take n consecutive service slots interior to a longer day. An arbitrary number of independent charge-only vehicles have consecutive plug-in windows, divisible service, feasible fixed energy and no site coupling. Fix a known finite dictionary P of strictly positive daily rate shapes. Each EV can use any shape restricted to any consecutive plug-in window with any positive scale and any feasible energy. A fleet is a nonnegative real combination of types, with the type containing the shape, window and normalized energy. Only its weights are unknown. All single-interval minimum and maximum energies on the day are given exactly.

For a set S the aggregate floor is L(S)=sum_i [c_i(S)-k_i]_+, where c_i is slot capacity and k_i is total spare capacity. Two disjoint windows A,B admit upper commitments x,y iff x>=L(A), y>=L(B) and x+y>=L(A union B). This follows from the three cuts for routing divisible energy into A, B and their complement. The joint floor can be recovered by minimizing x+y over feasible ceilings, as an actual minimizing schedule gives equality. Pairs are alternatives. We require all pairs separated by a nonempty gap within service.

## Theorem

For each service hull H=[u,v] with v-u>=2, let G range over nonempty intervals strictly interior to H. Form a zero-one matrix D_H with rows G and one column for each (p,s), where p is a dictionary shape and s is a distinct sum p(G) in this hull. Entry (G,(p,s)) is 1 if p(G)=s and 0 otherwise. Then the worst-case minimum number of extra exact scalar linear measurements of type weights, even with deterministic adaptive queries, is

    sum over H of rank_R(D_H).

The formula is for the full menu. Restricted menus need not be closed under the operations below. No requirement of a flat reference type. Rates must allow restriction to every subwindow and variation in energy. A fixed known list of sessions is a different information model.

## Proof

For S=H minus G, take the mixed endpoint difference of L, subtracting its values with each endpoint separately removed and adding the value with both removed. Smaller sets are either shorter-hull targets, intervals or empty. Thus this transform is triangular and invertible given the reports.

Only a vehicle covering both endpoints contributes to the difference. Consecutive availability implies it covers H. For a given shape its difference depends on G only through p(G), since the endpoint capacities are fixed. The vector over gaps therefore lies in the column space of D_H. Query a row basis per hull, in increasing hull length, using the original union floors. Then recover the mixed differences and invert. This proves attainability.

For necessity, use signed combinations of feasible vehicle columns as tests on the rows of all floor evaluations. On any subwindow W and shape p, these span every function f of p(S intersect W) on its finite attainable totals with f(0)=0. Indeed take hinges at zero and all distinct positive totals except the largest. Their evaluation matrix on positive totals is triangular with strictly positive diagonal. Each corresponds to feasible slack. For W empty the zero function suffices.

Take the signed combination f on H minus its two endpoint deletions plus the double deletion using the same f. This column vanishes unless S contains both endpoints. Otherwise it equals

    f(t+a+b)-f(t+a)-f(t+b)+f(t),

with a,b the positive endpoint capacities and t the selected internal capacity. The output can be prescribed arbitrarily at each distinct t. Set the values f(t+a+b) successively in increasing t, taking unset smaller arguments zero. Strict positivity makes each leading argument new. In particular prescribe zero for a full interior, and the desired gap-sum indicator on all other totals. This column annihilates every ordinary interval and supplies the desired D_H column on hull H. It is zero on strictly shorter hulls and all other hulls of equal length.

It remains to preserve upper reports. These are equivalent to complementary floors given the full-day total. The only additional sets are wrapping arcs, the day minus a nonempty strictly internal interval. For each positive gap sum s under the same p, use the preceding construction on the hull from the first day slot to slot j to indicate both endpoints present and missing interior capacity s. This vanishes on all ordinary intervals and all service targets. On wrapping arcs it indicates an omitted gap of sum s ending strictly before j. If the gap covers j, the endpoint is absent. If after j, the missing sum is zero. Differencing successive j values isolates each gap by end and sum, since positive rates make its start unique. These columns cancel arbitrary wrapping effects while leaving the service rows unchanged.

Select independent columns per hull. The resulting block triangular evaluation matrix has rank at least the claimed sum while initial reports are fixed. On the finite set of types used, start with all weights positive and fix the algorithm's transcript. Fewer scalar linear queries leave a perturbation in their common kernel preserving the initial reports and changing some target. Sufficiently small perturbations keep weights positive. Identical answers induce identical future queries, a contradiction. This proves necessity.

## Consequences

1. For one shared shape the contribution is the number of distinct gap sums per hull. Full information is necessary exactly when all interior gap sums are distinct (it suffices to check the largest hull). A flat profile gives binom(n,3). A shared ramp p_t=1+delta*t with t=1,...,n and 0<delta<1/n^2 gives binom(n+1,4). Different lengths fall into disjoint unit bands. Equal-length sums strictly increase with start. Rescaling to stay under a nominal cap changes no collisions. Even monotone common variation arbitrarily close to flat is sufficient. It does not imply large numerical errors.
2. For n>=4 the flat count is the minimum possible. In a hull with m internal slots, prefixes alone yield m different sums. If one profile has exactly m sums, the left prefixes and right suffixes exhaust them in the same sorted order. More directly, remove the last slot. At least m-1 sums remain, and the full sum is new. Equality forces both the first and last m-1 slots to be constant by induction, overlapping for m>=3. At m=2 equality forces equal singleton weights. Thus the minimum is attained iff every shape is constant on slots 2 through n-1. The two service endpoints may vary.
3. For flat rates with optional one-slot fractional reduction in a permitted set P0, group by gap length g. Within the m interior slots mark the permitted positions R. The block rank is 1+|R|-h_g, with h_g the number of residue classes modulo g entirely marked. Indeed membership of the marked positions in the gap, together with a constant, spans the columns on that length. Different lengths cannot collide for any shape because the reduction lies strictly between zero and one. Differencing consecutive gap rows leaves projected incidence vectors e_i-e_(i+g). They form chains by residue. On a complete chain the rank loses one, and on a partially marked chain projection gives full marked rank. Sum over g and H. This also covers one fixed common dip. counts.py implements the expression.
4. Simultaneous changes are covered by the general dictionary formula whenever rate shapes are positive. True zero-capacity outages and fixed exogenous energy restrictions are outside this proof. The information count concerns real linear answers, not bytes, fixed-precision reconstruction, or optimization complexity.
