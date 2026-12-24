# Referee report: Multidimensional Deterrence Curves (theory)

**Manuscript reviewed.** Draft of December 24, 2026, repository commit `05417e9`, `Multidimensional_Deterrence_Theory.md`.
**Scope.** Sections 2–3 and Appendices A–E. The French fuel application is reviewed separately.

## Summary of the contribution

The paper extends the two-actor, one-outcome deterrence-curve framework of Berman et al. (2026) to N actors, n outcomes and arbitrary move schedules. Each actor has a response function into its own block of the state. A schedule divides the actors into ordered groups that update together. The derivative of one round is the ordered product of the group-update Jacobians,

$$
J_{\mathrm{round}} = D_X\Phi(X^*) = H_{S_q}\cdots H_{S_1},
$$

and local stability follows from its spectral radius. The main results are:

1. With two alternating actors and one outcome, the construction reproduces the scalar slope-product condition (Section 2.2).
2. With n outcomes, the isolated-dimension conditions are neither necessary nor sufficient for stability (Proposition 1).
3. Every schedule in which each actor updates once has the same fixed points (Appendix D).
4. Schedules can nonetheless differ in local stability, and a feedback loop through a third actor can destabilize a system whose bilateral products are zero (Appendix D.1).
5. Two-actor results cover existence, local and global uniqueness, local and global stability, stable manifolds and comparative statics (Theorems 1–6, Propositions 1–2). They are extended to the round map in Appendix D.2. Appendix C gives trace–determinant conditions for n = 2. Appendix E derives the response blocks from myopic multiproduct profit maximization.

## Overall assessment

**Recommendation: major revision.** The framework is clearly presented and the results I checked are correct. Proposition 1 is a useful and memorable point. Building the round derivative as an ordered product of update Jacobians is clean and general.

The revision should address three issues before the theory can carry the paper.

- **Positioning.** The core mathematics is close to a large existing literature on Cournot adjustment stability, the correspondence principle, and Jacobi versus Gauss–Seidel iteration. None of it is cited, so the contribution is hard to assess.
- **Schedule comparisons.** These mix per-round and per-move rates. They also omit a known theorem: when responses are nonnegative, simultaneous and sequential updating always give the same stability classification.
- **Classification.** Table 1 is applied to a full-state Jacobian whose zero eigenvalues are structural. Under sequential schedules, some categories become unreachable or misleading.

I found no false theorem. Most of the fixes are short additions or restatements.

## Major comments

### 1. The contribution needs to be positioned against existing work

Several central results have close precedents.

- **Pairwise-stable, system-unstable adjustment.** Theocharis (1960) showed that simultaneous Cournot adjustment with linear demand and constant costs is stable for two firms, borderline for three and unstable for four or more. Fisher (1961), Hahn (1962), Okuguchi (1976) and Al-Nowaihi and Levine (1985) study how adjustment speeds and schedules change this. The abstract's claim that "stable bilateral interactions can coexist with an unstable system" is the same phenomenon.
- **Simultaneous versus sequential updating.** The simultaneous round is a block Jacobi iteration, and the sequential round is a block Gauss–Seidel iteration on the same fixed-point problem. Stein and Rosenberg (1948) and Varga (*Matrix Iterative Analysis*) compare the two exactly. Best-response dynamics in games uses the same distinction.
- **Stability and comparative statics.** Proposition 2 and equation (G.3) follow Samuelson's correspondence principle. Dixit (1986) develops the oligopoly version.

The paper should cite these and say precisely what is new. My reading is that the new elements are:

- the block structure across outcomes, with Proposition 1 as the cleanest result;
- the classification of contracting modes that mix outcomes, linked to complete and selective deterrence;
- a single treatment covering any once-per-round schedule.

### 2. Schedule comparisons need a common time scale

A simultaneous round and a sequential round each contain one update per actor. However, a disturbance travels one link per simultaneous round and up to N − 1 links per sequential round. Comparing spectral radii per round therefore mixes rates per round and rates per transmission step.

- In the first D.1 example, the sequential radius 1.331 is exactly the cube of the simultaneous radius 1.1. Both schedules grow at the same rate per move.
- With two actors, the simultaneous Jacobian has eigenvalues equal to ±√λ for each eigenvalue λ of M = J^B J^A. Its spectral radius is therefore the square root of the sequential one. The empirical medians in Table 6 (0.379² ≈ 0.144 against 0.152) reflect this.
- With two actors, forward and reverse sequential orders always share their nonzero spectrum, because J^A J^B and J^B J^A do.

Define a normalized rate, such as ρ^{1/k} where k is the number of transmission steps per round, or a rate per unit of time under an explicit timing model. Then distinguish two claims. A change in stability *classification* across schedules, as in the second D.1 example (−1.2 against modulus 0.465), is substantive. A difference in radius *size* under the same classification mostly reflects the time scale.

### 3. A missing theorem: with nonnegative responses, the schedule cannot change stability

Let the simultaneous response Jacobian B be nonnegative with zero diagonal blocks. The Stein–Rosenberg theorem, and Varga's comparison theorem for regular splittings, then give exactly one of:

- ρ_seq = ρ_sim = 0;
- ρ_seq < ρ_sim < 1;
- ρ_seq = ρ_sim = 1;
- 1 < ρ_sim < ρ_seq.

So with strategic complements, simultaneous and sequential updating always agree on stability. Sequential updating only contracts or diverges faster. I checked this on 20,000 random nonnegative systems with 2–4 actors and two outcomes each, using block-sequential updates as in (G.2), and found no exceptions.

The abstract's claim that schedules "can differ in local stability" therefore needs some negative cross-responses, as in D.1, where every slope is −0.6. This deserves its own proposition. It tells readers when schedule uncertainty matters, and it explains why every fitted fuel market is stable under all three schedules.

A related result holds by Perron–Frobenius monotonicity. For nonnegative Jacobians, the full system's radius is always at least the largest radius of any principal subsystem, bilateral subsystems included. The paper should state this, because it determines when the bilateral-versus-system comparison is informative.

### 4. Classifying equilibria with the full-round Jacobian

Section 2.3 notes that the full-round spectrum consists of the eigenvalues of M plus n structural zeros, one for each overwritten coordinate. Section 3.1 nevertheless classifies equilibria (Table 1) by the full-round Jacobian. This causes three problems.

- Under any schedule with more than one group, at least one block is overwritten. "Fully unstable (repeller)" can then never hold, and every unstable equilibrium is classified as a saddle.
- The condition in Theorem 6 that the map be a local diffeomorphism never holds for the full-state round map under sequential schedules. So the unstable-manifold statement does not apply there.
- "Partial stability" is then partly an artifact of how the state is written down.

Appendix A correctly uses the reduced matrix M for two actors. The general N-actor case needs an analogous reduction. The classification should use the nonzero spectrum, or the round map restricted to the coordinates that are not overwritten, and the paper should show how to identify that reduced state for any schedule.

### 5. Boundary equilibria are central to the theory but outside its results

Complete deterrence (zero damage in every coordinate) and selective deterrence (zero in some coordinates) are introduced as headline concepts. Both are boundary equilibria of the nonnegative orthant. Theorems 2, 4 and 6 and the Proposition in Section 3.1 assume an interior equilibrium. The text says only that "at a boundary, the relevant perturbations must be feasible."

If responses are floored at zero, the map is piecewise smooth at the boundary, and stability depends on which constraints bind (Appendix A notes the kinks). A short result is needed. For example: if the binding coordinates are strictly inactive, meaning their unconstrained response is strictly negative, stability is governed by the Jacobian restricted to the free coordinates. Without such a result, the paper cannot say when complete or selective deterrence is stable, which is the policy question the framework is meant to answer.

### 6. Proofs that rest on citations, and responses with memory

- **Instability in Theorem 4.** The proof cites a "discrete-time linearized instability theorem" (Kuznetsov 2004) for a map that is only continuously differentiable and need not be invertible. The result is true. The authors should confirm that the cited statement covers non-invertible maps, or give the short direct proof, for example via the unstable eigenspace and an adapted norm.
- **Stable manifolds for non-invertible maps (Theorem 6).** The stable-manifold proof cites Teschl (2012, Section 10.4). Check that the cited result allows a singular stable block, because sequential round maps always have one.
- **Responses with memory (Appendix D).** The appendix covers a history that shifts after the round. It then says that when the history shifts within a round, "the equilibrium correspondence needs to be checked," and stops. The empirical section finds that earlier moves matter (Appendix G, Table 7), so this case needs a result. At minimum, state conditions under which fixed points with constant history coincide across schedules.
- **Author validation.** The paper states that Appendices A–B are pending author validation and that AI tools assisted with derivations. Every proof should be independently verified line by line before submission.

### 7. Model primitives in the N-actor case

Section 2.1 defines the state as *damage suffered*. Section 2.4 switches to each actor's *move vector* x_i, with responses R_i(X). The mapping from moves to damage, and in particular how damage from several rivals is aggregated, is never specified. This matters for the deterrence interpretation:

- Complete deterrence is defined on damage, not on moves.
- In conflict settings, an actor typically responds to total damage suffered, which pools across rivals.

Spell out the damage map D^i = g_i(X), write responses as R_i(g_i(X)), and show how the chain rule enters the blocks J_ij.

## Comments on the profit foundation (Appendix E)

The derivations in E.1–E.3 and E.5 are correct; I checked (P.2), the sign cancellations in (P.3) and (P.5), and (P.7)–(P.8). One conceptual gap needs attention.

The profit foundation holds the reference prices p̄ fixed, so cuts are deviations from a fixed point in price levels. In the data, the reference resets at every action, so a "cut" is a first difference of price levels. The best-response dynamics of the price game run in levels, with Jacobian Db_i. A response function of cuts alone matches those dynamics only to first order, or when responses are linear. With quadratic terms, the response to a cut depends on the price level at which it starts, as (P.8) itself shows through the term Q p̄.

E.4 acknowledges this informally. The theory should either define the dynamic system in price levels and derive the cut representation as a local approximation, or state the conditions (such as linear demand) under which the cut system is exact. A nonzero fixed point in cuts implies prices that drift without bound, which the stationary profit model cannot generate. This should be stated plainly.

## Minor comments

1. **Equation labels.** Labels prefixed "G" appear in Section 2.4 and Appendix D, while Appendix G is about forecasts. Labels prefixed "E" appear in Section 4, while Appendix E uses "P". Renumber consecutively or by section.
2. **Notation for Jacobians.** "J" is used for J^A (a whole actor's Jacobian), J_ij (a block of the joint Jacobian), J_round and the fitted J_ij,m(X) in (E.3). Distinct symbols would help.
3. **Section 3.2.** It is two sentences and depends on Appendix D. Merge it into Section 3.1, or expand it with the invariance argument below.
4. **Regularity is the same under every schedule.** For singleton schedules, det(I − D_XΦ) = det(I − B)/det(I − L) = det(I − B), because L is strictly block lower triangular. So regularity, not only comparative statics, is invariant across schedules. Stating this would strengthen the Section 3.2 claim. The same argument works for grouped schedules.
5. **Transient amplification.** Section 3.1 notes that locally stable systems can amplify disturbances temporarily when modes are nonorthogonal, citing Trefethen (1997). In a deterrence application, the peak escalation after a shock may matter as much as eventual decay. Consider reporting max over k of ‖J_round^k‖ or the pseudospectral abscissa alongside ρ.
6. **The three-actor example.** In Section 2.4 and D.1 it has all bilateral products exactly zero. An example with nonzero but contracting bilateral feedback and an unstable system would make the abstract's claim more convincing.
7. **Proposition 1, necessity counterexample.** It needs mixed signs, and the paper should say so. With nonnegative J^A and J^B, each diagonal entry of M satisfies M_ii ≥ J^B_ii J^A_ii, and ρ(M) ≥ max_i M_ii. So if any isolated product exceeds one, the system is unstable. With nonnegative responses, the isolated conditions are therefore necessary for stability, though still not sufficient. Stating this sharpens Proposition 1.
8. **Table 1, "Critical" row.** Add that the linear test is inconclusive, matching the Proposition in Section 3.1.
9. **Theorem 3.** It requires a rectangular domain. Say whether K^A is assumed rectangular in the deterrence application, or how non-rectangular feasible sets are handled.
10. **Appendix C.** The bifurcation remark identifies fold, period-doubling and Neimark–Sacker boundaries. Either give the nondegeneracy conditions or drop the remark, because nothing later uses it.

## Checks performed by the referee

- Reproduced the Section 2.2 and 2.3 Jacobian products and the spectrum of J_round.
- Verified both Proposition 1 counterexamples: eigenvalues of C² equal 1.44 and 0.16; and |λ| = 0.12 for both eigenvalues of C², with trace 0.1 and determinant 0.12.
- Verified the Appendix A.1 example: d* ≈ 0.3874, λ₊ ≈ 0.4675, λ₋ ≈ 0.1040, sup ‖J‖∞ = 0.8 on [0,2]², and invariance of K.
- Verified both D.1 examples, including the sequential matrix, its characteristic polynomial λ(λ² − 0.864λ + 0.216) and the modulus √0.216 ≈ 0.465.
- Checked the Appendix D fixed-point equivalence argument and the Table C1 criteria.
- Checked the Appendix E derivatives (P.2), (P.5), (P.7) and (P.8).
- Simulated 20,000 random nonnegative block systems to confirm the Stein–Rosenberg ordering under the paper's block-sequential update. No violations.

The proofs of Theorems 4 and 6 were checked for structure only, not against the cited sources.

## References suggested to the authors

- Al-Nowaihi, A., and P. L. Levine (1985). The stability of the Cournot oligopoly model: a reassessment. *Journal of Economic Theory* 35(2), 307–321.
- Dixit, A. (1986). Comparative statics for oligopoly. *International Economic Review* 27(1), 107–122.
- Fisher, F. M. (1961). The stability of the Cournot oligopoly solution: the effects of speeds of adjustment and increasing marginal costs. *Review of Economic Studies* 28(2), 125–135.
- Hahn, F. H. (1962). The stability of the Cournot oligopoly solution. *Review of Economic Studies* 29(4), 329–331.
- Okuguchi, K. (1976). *Expectations and Stability in Oligopoly Models*. Springer.
- Samuelson, P. A. (1947). *Foundations of Economic Analysis*. Harvard University Press.
- Stein, P., and R. L. Rosenberg (1948). On the solution of linear simultaneous equations by iteration. *Journal of the London Mathematical Society* 23(2), 111–118.
- Theocharis, R. D. (1960). On the stability of the Cournot solution on the oligopoly problem. *Review of Economic Studies* 27(2), 133–134.
- Varga, R. S. (2000). *Matrix Iterative Analysis*, 2nd ed. Springer.

Bibliographic details are from memory and should be checked before citing.
