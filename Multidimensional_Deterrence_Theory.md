# Multidimensional Deterrence Curves

*Draft dated December 16, 2026*[^ai-disclosure]

**Draft warning.** Everything after Section 5 has yet to be thoroughly vetted. [Appendix A](#two-actor-theorems) and [Appendix B](#two-actor-proofs) are pending author validation.

[^ai-disclosure]: **Acknowledgments and AI disclosure.** In December 2026, [OpenAI ChatGPT](https://chatgpt.com/) and [Codex](https://openai.com/codex/) helped draft and revise text, develop and check derivations, and write the code for the illustrative figures. Codex used GPT-6 for this disclosure on December 17. The authors are responsible for the manuscript.

## 1. What happens after one side responds?

Suppose an interaction has settled into a pattern. Each side responds to the damage it suffers, and the two responses bring the interaction back to the same levels. A *round* is one pass through the move schedule, with each actor updating once. Here A moves and B responds. After a small increase in damage, do successive rounds restore the old pattern or carry the interaction away from it? That is the question we mean by *local stability*.

Start with the case in Berman et al. (2026): two sides and one measure of damage. Put the damage suffered by A on the horizontal axis and the damage suffered by B on the vertical axis. A's response tells us how far to move vertically. B's response tells us how far to move horizontally. At the intersection, neither move changes the damage levels. The same pair of damage levels is an equilibrium in both panels of Figure 1. In the left panel, alternating responses bring the interaction back toward the intersection. In the right panel, the responses move it away. A’s response is identical in the two panels. What changes is how much of one side’s response comes back through the other side.

![Two response curves with the same equilibrium. Solid teal is A’s response, dashed rust is B’s response, and the arrows show successive responses after a small deviation. The deviation shrinks on the left and grows on the right.](research/theory/figures/two-player-response-curves.png){width=85% fig-alt="Two panels show response curves crossing at the same damage levels. Arrows move toward the intersection on the left and away from it on the right."}

**Figure 1. The same equilibrium can be stable or unstable.** *Illustrative model.* Both panels use hypothetical response curves chosen to intersect at the same point. A's response slope is 1.2 in both panels. B's slope is 0.5 on the left and 1.1 on the right, measured as the change in damage suffered by A per unit of damage suffered by B. B's curve is drawn with its input on the vertical axis.

\newpage

## 2. More outcomes and more actors

The same question arises when there is more than one way to respond. Consider two fuel retailers that can change the price of diesel and regular gasoline. A diesel cut could prompt a rival to cut gasoline, which can in turn induce another diesel cut.

Adding an actor opens another route. In Figure 2, A responds to C, B responds to A, and C responds to B. When A moves, then B, then C, the change returns to C about a third larger. Every two-actor pair has a zero reciprocal slope product, since each pair lacks a return link. The return path runs through all three actors.

![A three-actor feedback loop from C through A and B back to C.](research/theory/figures/three-actor-feedback-loop.png){width=84% fig-alt="Three arrows form a loop from C to A to B and back to C. Each arrow is labeled 1.1."}

**Figure 2. A shock can return through three actors.** *Illustrative model.* Each link has an assumed response slope of 1.1. After A, B, and C respond in sequence, C's deviation is $1.1^3=1.331$ times its starting value.

The test is the same in each case. Follow a small deviation through a full update and ask whether repeated updates damp it. With more outcomes or actors a deviation has several components, so we need a matrix to track where each component goes.

\newpage

## 3. From the picture to a stability test

### 3.1 One outcome: what comes back after a round?

Let $D^A$ be the damage A suffers and $D^B$ the damage B suffers. A's response $R^A$ determines the damage B suffers. B's response $R^B$ takes that new value and determines the damage A suffers at the start of the next round.

We index the dynamics in *action space*, with one index per action. Let $D^j_a$ be the latest damage suffered by actor $j$ just after action $a$. A moves at $a$, using the damage $D^A_{a-1}$ from B's preceding action. B responds at $a+1$, completing the round.

$$
D^B_a=R^A(D^A_{a-1}),\qquad
D^A_{a+1}=R^B(D^B_a)=R^B\bigl(R^A(D^A_{a-1})\bigr).
$$

At the intersection of the two curves, one full round brings A back to the same damage level. Start with a small deviation $h=D^A_{a-1}-D^{A*}$. At action $a$, A passes on approximately $(R^A)'(D^{A*})h$ to B. B's response then gives

$$
D^A_{a+1}-D^{A*}\simeq(R^B)'(D^{B*})\,(R^A)'(D^{A*})\,h.
$$

Small deviations die out when the absolute value of the slope product is below one.

In Figure 1, the slope product has modulus below one in the left panel and above one in the right. So a small deviation shrinks on the left and grows on the right, even though both panels have the same equilibrium damage levels. This is the scalar stability argument in Berman et al. (2026, Section 2.2 and Figure 1).

The product follows the change that returns to A. We can also track both damage levels after each move. That gives us the update matrices we will use when several players or outcomes can carry a shock forward.

\newpage

### 3.2 Generalizing the theory

Keep the latest damage levels in the order $(D^A,D^B)$. A moves at $a$ and B responds at $a+1$.

**A moves first.** At action $a$, A sets $D_a^B=R^A(D^A_{a-1})$ and carries $D^A_{a-1}$ forward. The Jacobian of this move is

$$
H_{\{A\}}=
\begin{pmatrix}
1&0\\
(R^A)'(D^A_{a-1})&0
\end{pmatrix}.
$$

The $1$ carries a change in $D^A$ forward one-for-one. The slope below it gives the effect on A's response. Changes in the old $D^B$ disappear when A replaces it, giving the second column of zeros.

**B responds.** At action $a+1$, B sets $D^A_{a+1}=R^B(D^B_a)$ and carries $D^B_a$ forward. The Jacobian of this move is

$$
H_{\{B\}}=
\begin{pmatrix}
0&(R^B)'(D^B_a)\\
0&1
\end{pmatrix}.
$$

**One full round.** Write $J^A=(R^A)'(D^A_{a-1})$ and $J^B=(R^B)'(D^B_a)$ for the two slopes. A's matrix acts first, so it goes on the right.

$$
J_{\rm round}=H_{\{B\}}H_{\{A\}}
=
\begin{pmatrix}0&J^B\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\J^A&0\end{pmatrix}
=
\begin{pmatrix}J^BJ^A&0\\J^A&0\end{pmatrix}.
$$

**Follow a shock.** At equilibrium, evaluate $J^A$ at $D^{A*}$ and $J^B$ at $D^{B*}$. If A suffers $h$ extra, its move passes approximately $J^A h$ to B. B's response passes approximately $J^B J^A h$ back to A. That is the first column of $J_{\rm round}$ multiplied by $h$:

$$
J_{\rm round}
\begin{pmatrix}h\\0\end{pmatrix}
=
\begin{pmatrix}J^B J^A h\\J^A h\end{pmatrix}.
$$

The matrix is triangular, so its eigenvalues are $J^B J^A$ and zero. Small shocks die out if the slope product has modulus below one.

### 3.3 Several outcomes: each response has several slopes

With several outcomes, each of the two slopes in the worked example becomes a matrix. Let $j$ index the actor who suffers damage and $n$ denote the number of outcomes. The damage vector and the two response functions are

$$
D^j=(D_1^j,\ldots,D_n^j)^\top\in\mathbb R_+^n,\tag{1}
$$

$$
D^B=R^A(D^A),\qquad D^A=R^B(D^B).\tag{2}
$$

An equilibrium can still be found by asking what returns to A after A moves and B responds. Write $F$ for that round. Solve

$$
F(D^{A*})-D^{A*}=0,\qquad F=R^B\circ R^A.\tag{3}
$$

Then $D^{B*}=R^A(D^{A*})$. The difference from the scalar case is what each player does with a small change. For instance, an increase in outcome 1 can change both the outcome-1 and outcome-2 responses. It gives us a column of slopes. Stack the columns for all inputs and call the resulting matrix $J^j$:

$$
J_{k\ell}^j(D^j)=\frac{\partial R_k^j(D^j)}{\partial D_\ell^j}.\tag{4}
$$

Rows are outcomes the actor generates. Columns are outcomes the actor experiences. The diagonal gives the response within the same outcome. An off-diagonal entry gives a response in a different outcome. Either kind of slope can be positive or negative. This lets the data distinguish, for example, whether a rival's diesel price cut induces a deeper gasoline cut or a smaller one.

Keep the state in the order $(D^A,D^B)$ from the worked example. Evaluate $J^A$ at $D^{A*}$ and $J^B$ at $D^{B*}$. In the update Jacobians, the scalar slopes become $n\times n$ matrices, the ones become identity blocks, and the zeros become zero blocks:

$$
H_{\{A\}}=\begin{pmatrix}I_n&0\\J^A&0\end{pmatrix},
\qquad
H_{\{B\}}=\begin{pmatrix}0&J^B\\0&I_n\end{pmatrix},
\qquad
J_{\rm round}=H_{\{B\}}H_{\{A\}}
=\begin{pmatrix}J^BJ^A&0\\J^A&0\end{pmatrix}.
$$

Each $H$ and $J_{\rm round}$ is $2n\times 2n$. As before, A overwrites the old $D^B$. This time that gives a whole block of zero columns. The top-left block maps a deviation in A's damage from before A's move to after B's response:

$$
\Delta D_{a+1}^A\simeq M\Delta D_{a-1}^A,\qquad
M=J^B(D^{B*})J^A(D^{A*}).\tag{5}
$$

This is the same calculation as multiplying two slopes. The multiplication now adds up the routes by which a change can return to A. An increase in outcome 1 can return through outcome 1 at B or through outcome 2 at B.

After $k$ rounds, multiplying the initial pair of deviations by $J_{\rm round}^k$ gives the linearized change in both damage vectors. The full matrix has the eigenvalues of $M$ and $n$ additional zeros. Along an eigenvector, each round scales the deviation by its eigenvalue $\lambda$. If every eigenvalue has $|\lambda|<1$, all sufficiently small deviations stay nearby and converge back for a smooth response map at an interior equilibrium. One eigenvalue outside the unit circle is enough for instability. With spectral radius exactly one, curvature or higher-order terms can determine stability. Section 5 compares the five equilibrium types.

## 4. Who moves when?

In Figure 2 the change makes it back to C in a single round because A sees C's earlier move, B sees A's new move, and C sees B's new move. If everyone moves at the same time, B sees the *old* move by A and the change takes three simultaneous updates to get back to C. Timing can also change the stability conclusion. Figure 3 keeps the response functions and the equilibrium fixed. Each player moves in the opposite direction from a rival's move, by 0.6 units per unit of change. If all three respond to the old state, their adjustments reinforce a common swing. If they move in order, each later player can respond to adjustments already made, and the swings die out.

![Distance from a common equilibrium after a joint shock, under two update schedules.](research/theory/figures/same-equilibrium-different-timing.png){width=90% fig-alt="The simultaneous path grows from one to more than three times its initial distance, while the sequential path converges to zero."}

**Figure 3. Timing can change stability at the same equilibrium.** *Illustrative model.* Both paths are simulated using an assumed response slope of $-0.6$ to each rival and the same starting deviation for all three players. Each point follows one update of all players, either simultaneously or sequentially in the order A, B, C. The derivation is in Appendix D.

### 4.1 A full update with any number of players

Let $N\ge2$ and $d\ge1$ be arbitrary integers. For each ordered pair $i\ne j$, let $z^{ij}\in\mathbb R^d$ describe the outcomes actor $i$ generates for actor $j$. For damage outcomes these coordinates are nonnegative. Signed outcomes can represent changes in posted prices. Hold the conditions $s$ fixed throughout the analysis. Write $x_i=(z^{ij})_{j\ne i}$ for actor $i$'s outgoing block, and stack the blocks as $X=(x_1,\ldots,x_N)$. The state has $m=N(N-1)d$ coordinates when each sender–recipient link is recorded separately. When each actor makes one move vector observed by all its rivals, write $x_i\in\mathbb R^d$ instead and $m=Nd$. The results below allow either representation and, more generally, blocks of sizes $m_i$ with $m=\sum_i m_i$.

Each actor has a response function $R_i(X;s)$ with output in its own block. In the directed model, $R_i$ can condition separately on all incoming vectors $z^{ki}$ for $k\ne i$. For example, the response to outcome $\ell$ can depend on which rival generated it, and actor $i$ can direct its response to a different recipient or outcome $k$. If behavior depends on previous rounds, retain the relevant history in the state and specify how it updates.

An equilibrium satisfies $x_i^*=R_i(X^*;s)$ for every $i$. A round applies the groups $S_1,\ldots,S_q$ in order, with each actor belonging to exactly one group. The update $U_S$ replaces the blocks of actors in $S$ with their responses to the state at the start of that update. It carries the other blocks forward. Within a group, everyone sees the same starting state. The full-round map is

$$
\Phi=U_{S_q}\circ\cdots\circ U_{S_1}.
\tag{G.1}
$$

A group containing everyone gives the simultaneous response map $\mathcal R(X;s)=(R_1(X;s),\ldots,R_N(X;s))$. Groups of one actor give sequential moves, and groups of different sizes let some actors move together before others respond. These schedules share the same equilibria. A joint solution leaves every group update unchanged. If a full round returns to its starting state, each actor's block must already have returned to its starting value at its only update. Appendix D gives the argument.

### 4.2 The Jacobian of a round

Write $J_{ij}=\partial R_i/\partial x_j$ at $X^*$, holding $s$ fixed. Rows index components of actor $i$'s response and columns index components of actor $j$'s move. The $m_i\times m_j$ block records how actor $i$ responds to actor $j$. In the directed model, the derivative of $R_k^{ij}$ with respect to $z_\ell^{uv}$ is zero unless $v=i$ and $u\ne i$ when responses condition only on incoming outcomes. In the one-vector-per-actor model, a diesel response to another actor's gasoline move is an off-diagonal entry within a rival's block.

The $H$ matrices in Sections 3.2 and 3.3 each update one actor's block. For a group $S$, the full-state Jacobian is $H_S=DU_S(X^*)$. For every actor $i$ in the group, put the response derivatives $(J_{i1},\ldots,J_{iN})$ in block row $i$. The other block rows are the corresponding rows of the identity, which carry forward those actors' moves. The chain rule gives the **full-round Jacobian**

$$
J_{\rm round}=D\Phi(X^*)=H_{S_q}\cdots H_{S_1}.
\tag{G.2}
$$

For example, when A and B move together and C responds next, $J_{\rm round}=H_{\{C\}}H_{\{A,B\}}$. When everyone moves together, $J_{\rm round}=(J_{ij})_{i,j=1}^N$. With rival-only responses, each actor's own diagonal block of this simultaneous matrix is zero.

A small deviation is passed through the successive updates. After $k$ rounds its linear approximation is $J_{\rm round}^k\Delta X_0$. At a smooth interior fixed point, $\rho(J_{\rm round})<1$ guarantees local asymptotic stability, $\rho(J_{\rm round})>1$ implies instability, and $\rho(J_{\rm round})=1$ generally requires higher-order analysis. Contracting and expanding modes can involve several actors and outcomes at once. Appendices A and D give conditions for uniqueness, convergence from a larger set of starting points, and how equilibrium changes when the underlying conditions change.

\newpage

## 5. Types of equilibrium

Let $\lambda$ denote an eigenvalue of the full-round Jacobian. Its modulus $|\lambda|$ tells us whether the associated mode contracts, expands, or lies on the unit circle. A mode can involve several actors and outcomes at once.

**Table 1. Local equilibrium types in arbitrary dimension**

| Type | Spectral criterion | What happens after a small shock? |
|-------------------------|---------------------|----------------------------------------------------------------|
| Fully stable | All $|\lambda|<1$ | Every sufficiently small shock stays nearby and eventually dies out. |
| Partially stable (saddle) | Some $|\lambda|<1$, some $|\lambda|>1$, none equal to $1$ | Shocks on the local stable manifold die out. Arbitrarily small shocks can also move the system away, so the equilibrium is unstable overall. |
| Fully unstable (repeller) | All $|\lambda|>1$ | Every nonzero shock that starts sufficiently close eventually leaves a small neighborhood. |
| Critical | Some $|\lambda|=1$, none above $1$ | The eigenvalue test alone generally leaves open whether nearby paths return, persist, or move away. |
| Critical and unstable | Some $|\lambda|=1$, some $|\lambda|>1$ | An expanding mode already makes the equilibrium unstable. The behavior associated with the unit-modulus modes may still depend on higher-order terms. |

Apply the classification to the state you are tracking. In the two-actor alternating example, $M$ in (5) tracks the damage that returns to A. The full-state matrix $H_{\{B\}}H_{\{A\}}$ also includes $n$ zero eigenvalues for the overwritten damage to B. These add contracting directions and leave the spectral radius unchanged.

A critical equilibrium sits on the threshold of the eigenvalue test. Let $z_k$ be a deviation after $k$ full rounds. The updates $z_{k+1}=z_k-0.5z_k^3$ and $z_{k+1}=z_k+0.5z_k^3$ both have derivative $+1$ at $z=0$. The first brings small deviations back to zero. The second pushes them away. If the update is exactly $z_{k+1}=z_k$, the deviation persists. All three have the same slope at equilibrium. An equilibrium with a critical mode is distinct from a kink in the response function, where the ordinary derivative may fail to exist.

![Five panels compare normalized deviations after shocks to fully stable, saddle, repelling, critical, and critical-and-unstable equilibria.](research/theory/figures/local-equilibrium-types.png){width=100% fig-alt="The stable paths fall to zero. The saddle has one falling and one rising path. Both repeller paths rise. At derivative plus one, nonlinear examples fall or rise and the identity update stays flat. The critical-and-unstable example has one flat and one rising path."}

**Figure 4. How small shocks evolve in each equilibrium type.** *Illustrative model.* The paths use hypothetical update rules and start at the same normalized deviation of one. The critical panel compares the two cubic updates above with the identity update. The last panel includes an expanding mode and illustrates its critical mode with the identity update. The curves show selected directions of adjustment.

## 6. Application to French fuel prices

Response curves give us two empirical questions. First, at what level of damage do the responses reproduce one another? Second, what happens if an interaction starts a little away from that level? These questions can have different answers across settings. A low-harm equilibrium can be fragile, and a high-harm equilibrium can draw the interaction back after a shock. At a damage equilibrium, zero damage in every outcome is complete deterrence. Zero damage in some outcomes is selective deterrence if other forms of damage persist. Where an equilibrium is on the boundary, the relevant deviations are those the players can actually experience.

In the French retail fuel panel, the actors are local brands and the outcomes are diesel and E10 price changes. We apply the stability test to fitted responses across 385 markets and 6,360 market-months. Each brand's hourly response depends on the rivals' moves in the preceding two hours and on the price gaps at the start of that window. The full update therefore tracks recent price history alongside current prices. Two directions in that state correspond to constant common shifts in diesel and E10 prices. We set those directions aside to ask whether the brands' prices return toward their baseline gaps.

At the point estimates, the relative-price dynamics contract in 6,258 market-months (98.4%). The 102 cases above one come from five distinct brand rosters, with a maximum spectral radius of 1.00062. Those estimates sit close to the threshold. In the most observed three-brand roster, we simulate a one-cent diesel cut at Esso. The resulting relative diesel price gap shrinks over the following week, while the E10 price gaps move in different directions. The two fuels can therefore follow different paths after the same initial deviation.

These results describe adjustment around the fitted baseline under the hourly response rule. Recovering a long-run absolute price equilibrium requires modeling the common price levels. Interpreting the responses as causal requires variation that separates strategic responses from common costs or posting schedules. The local test describes small shocks. For larger deviations, the *basin of attraction* is the set of starting points that return to an equilibrium under the full response functions.

**AI use in the empirical methods.** In December 2026, OpenAI Codex assisted with writing and checking Python code to construct the hourly brand panel, estimate directed response coefficients, and compute stability diagnostics for the observed brand rosters. The inputs were the [French government's fuel-price archive](https://www.prix-carburants.gouv.fr/rubrique/opendata/) and the [station-name and brand reference](https://www.data.gouv.fr/datasets/referentiel-des-noms-et-enseignes-de-stations-service-enrichi-par-openstreetmap/).

## Appendix A. Formal results for two alternating actors {#two-actor-theorems}


Let $K^A,K^B\subseteq\mathbb{R}_+^n$ denote feasible damage spaces, with arbitrary finite n. Write $x=D^A$, $F(x)=R^B(R^A(x))$, $G(x)=x-F(x)$, and $M(x)=J^B(R^A(x))J^A(x)$. An equilibrium solves $G(x^*)=0$, with $D^{B*}=R^A(x^*)$. The following results distinguish existence, uniqueness, and dynamic stability. Proofs are in [Appendix B](#two-actor-proofs). The first six theorems apply established mathematical results to the deterrence setting.

**Theorem 1 (Existence).** If both damage spaces are nonempty, compact and convex, the responses are continuous, and $R^A(K^A)\subseteq K^B,\ R^B(K^B)\subseteq K^A$, a deterrence equilibrium exists.

This follows from Brouwer’s fixed-point theorem (Border, 1985). No sign restrictions on marginal responses are required.

**Theorem 2 (Local uniqueness).** At an interior equilibrium with continuously differentiable responses in a neighborhood, the equilibrium is locally unique if

$$
\det(I_n-M(x^*))\ne0.\tag{6}
$$

The inverse function theorem (Rudin, 1976) implies that absence of an eigenvalue equal to positive one suffices for isolation. It does not exclude other equilibria elsewhere, nor is it necessary for isolation.

**Theorem 3 (Global uniqueness).** On a rectangular feasible domain, suppose F is continuously differentiable on an open neighborhood and $I_n-M(x)$ is a P-matrix throughout the domain. Then there is at most one equilibrium.

The P-matrix condition requires every principal minor to be positive (Gale and Nikaidô, 1965):

$$
\det[(I_n-M(x))_{SS}]>0,\qquad\varnothing\ne S\subseteq\{1,\ldots,n\}.\tag{7}
$$

Together with Theorem 1 this establishes uniqueness, but not stability.

**Theorem 4 (Local stability).** Suppose F is continuously differentiable near an interior equilibrium.

Let $M^*=M(x^*)$ and let $\lambda_i$ be its eigenvalues, counted with algebraic multiplicity. If $\rho(M^*)<1$, the equilibrium is locally asymptotically stable; if $\rho(M^*)>1$, it is unstable. If $\rho(M^*)=1$, linearization alone does not generally decide stability.

Here the spectral radius is

$$
\rho(M^*)=\max_{1\le i\le n}|\lambda_i|.\tag{8}
$$

With A moving at $a$ and B at $a+1$, the first-order dynamics over a pair of actions are $\Delta x_{a+1}\simeq M^*\Delta x_{a-1}$. Define the counts of contracting, expanding and critical modes:

$$
\begin{aligned}n_s&=\#\{i:|\lambda_i|<1\},\\ n_u&=\#\{i:|\lambda_i|>1\},\\ n_c&=\#\{i:|\lambda_i|=1\},\qquad n_s+n_u+n_c=n.\end{aligned}\tag{9}
$$

These count dimensions of real generalized eigenspaces, including both members of complex conjugate pairs (Kuznetsov, 2004).

Section 5 defines the equilibrium types. The counts here refer to the eigenvalues of the reduced full-round block $M$ in (5).

For hyperbolic equilibria ($n_c=0$), there are $n-1$ possible saddle configurations. We propose the stable-mode share

$$
S=n_s/n\tag{10}
$$

as a descriptive measure of the extent of linear contraction, not a measure of overall stability or basin size. Negative real eigenvalues imply alternating deviations; complex eigenvalues imply rotation in real invariant subspaces. Nonnormal matrices can exhibit transient amplification even when all modes ultimately decay (Trefethen and Embree, 2005). Local stability does not imply monotonic de-escalation.

**Theorem 5 (Global convergence).** Suppose $K^A$ is nonempty, closed, convex and invariant under F, which is continuously differentiable on a neighborhood. If for a common induced matrix norm

$$
\sup_{x\in K^A}\|M(x)\|\le c<1,\tag{11}
$$

then the equilibrium is unique on $K^A$, its basin is all of $K^A$, and after $k$ full rounds $\|F^k(x_0)-x^*\|\le c^k\|x_0-x^*\|$. The result follows from Banach’s contraction theorem (Border, 1985). For the infinity norm, the bound is on maximum absolute row sums. Neither actor need be a contraction individually. Pointwise spectral radii below one do not suffice for this uniform norm criterion.

**Theorem 6 (Stable and unstable manifolds).** At a hyperbolic interior equilibrium of a continuously differentiable map, the local stable manifold has dimension $n_s$. If F is a local diffeomorphism there, the local unstable manifold has dimension $n_u$.

The basin of attraction is

$$
\mathcal B(x^*)=\{x_0\in K^A:\lim_{k\to\infty}F^k(x_0)=x^*\}.\tag{12}
$$

When $n_u=1$, the stable manifold has codimension one and may form part of a basin boundary (Hirsch, Pugh and Shub, 1977; Shub, 1987). This generalizes the scalar escalation threshold. Departure from a local neighborhood need not imply unbounded escalation; trajectories may approach another equilibrium or invariant set. Basin geometry depends on the full response functions.

**Proposition 1 (Cross-dimensional responses).** For $n\ge2$, the isolated-dimension conditions $|J_{ii}^A J_{ii}^B|<1$ for every i are neither necessary nor sufficient for $\rho(J^B J^A)<1$.

Cross-dimensional responses may stabilize or destabilize the joint system. Appendix C illustrates both possibilities. Appendix B proves the general statement. Modes generally involve combinations of damage dimensions rather than individual dimensions.

**Proposition 2 (Equilibrium sensitivity).** If $F(x;\theta)$ is jointly continuously differentiable near a regular interior equilibrium satisfying (6), a locally unique differentiable equilibrium branch exists and obeys

$$
\frac{\partial x^*}{\partial\theta}=(I_n-M^*)^{-1}\frac{\partial F(x^*;\theta)}{\partial\theta}.\tag{13}
$$

An eigenvalue approaching positive one may amplify parameter changes that load on the sensitive mode. Unit-modulus eigenvalues identify potential bifurcations, subject to additional crossing and nondegeneracy conditions (Kuznetsov, 2004).

**Equilibrium damage.** Complete deterrence requires all components of both damage vectors to vanish; selective deterrence requires some but not all to vanish; pervasive incomplete deterrence occurs when all are positive. These classifications concern location, not stability. Boundary equilibria require feasible perturbations; nonsmooth responses may require directional analysis.

**Quadratic responses.** For actor $j$ and output dimension $i$, a general second-order specification is

$$
R_i^j(z)=\alpha_i^j+(\beta_i^j)^\top z+z^\top Q_i^jz,\qquad Q_i^j=(Q_i^j)^\top.\tag{14}
$$

Its gradient is $\beta_i^j+2Q_i^jz$. There are $2n[1+n+n(n+1)/2]$ coefficients across the actors. Coefficients may have either sign, subject to nonnegative predicted damage on the feasible domain. Flooring at zero introduces kinks where ordinary Jacobian tests may not apply. The worked example below illustrates the specification. Appendix C provides two-dimensional criteria.

### A.1 A quadratic example

Consider two identical actors and two dimensions of damage. Let $x=D_1^j$ denote human damage (casualties suffered by actor $j$), and $y=D_2^j$ denote physical damage (destruction of infrastructure and physical assets suffered by $j$). Both are measured in normalized damage units. The outputs $R_1$ and $R_2$ denote human and physical damage inflicted on the opposing actor, respectively. Consider the response functions

$$
R_1(x,y)=0.1+0.6x+0.2y-0.1x^2-0.05xy,\tag{15}
$$

$$
R_2(x,y)=0.1+0.2x+0.6y-0.1y^2-0.05xy.\tag{16}
$$

The linear coefficients are positive and the own-dimension quadratic coefficients are negative, implying diminishing marginal retaliation. The negative interaction term implies that damage in either dimension reduces the marginal response to damage in the other. The coefficients are illustrative, not estimates. We restrict attention to $K=[0,2]^2$ for each actor, on which both responses are nonnegative.

At a symmetric equilibrium all four damage levels equal d, so

$$
d=0.1+0.8d-0.15d^2,\qquad d^*=\frac{-0.2+\sqrt{0.1}}{0.3}\approx0.3874.\tag{17}
$$

The other root is negative and therefore inadmissible. The positive root represents incomplete deterrence in both dimensions. The Jacobian of either actor is

$$
J(x,y)=\begin{pmatrix}0.6-0.2x-0.05y&0.2-0.05x\\0.2-0.05y&0.6-0.2y-0.05x\end{pmatrix}.\tag{18}
$$

At the symmetric equilibrium, the composite Jacobian is $M^*=J(d^*,d^*)^2$.

**Stability.** The eigenvectors $(1,1)^\prime$ and $(1,-1)^\prime$ represent changes in aggregate normalized damage and in the composition of damage, respectively. The associated composite eigenvalues are

$$
\lambda_+=(0.8-0.3d^*)^2\approx0.4675,\qquad\lambda_-=(0.4-0.2d^*)^2\approx0.1040.\tag{19}
$$

Both lie strictly inside the unit circle. Thus the equilibrium is locally asymptotically stable. A perturbation that increases human and physical damage together dissipates more slowly, to first order, than a perturbation that redistributes damage between the two dimensions.

**Uniqueness on the feasible damage space.** On $K=[0,2]^2$, all four marginal responses are positive. The minimum response is 0.1 and the maximum is $R_1(2,2)=R_2(2,2)=1.1$. Hence K is invariant under either response function. The maximum absolute row sum of the Jacobian is attained at the origin, giving

$$
\sup_{z\in K}\|J(z)\|_\infty=0.8,\qquad\sup_{z\in K}\|M(z)\|_\infty\le0.64<1.\tag{20}
$$

The contraction mapping theorem therefore establishes that the equilibrium is unique on K (including asymmetric candidates) and globally attracting within K. The entire feasible square belongs to its basin of attraction.

**Implications.** Negative curvature limits retaliation as damage increases, while the interaction term allows the composition of damage to influence marginal responses. In this example marginal responses remain positive throughout the feasible square; negative marginal responses are permitted in the general theory but are not required here. The example does not establish global uniqueness on the unbounded nonnegative orthant, where the polynomial can predict negative damage. Nor does negative curvature alone guarantee stability or uniqueness: these follow here from the particular coefficients and invariant domain. Identical actors are assumed only for analytical tractability.

## Appendix B. Proofs of theorems and propositions {#two-actor-proofs}

[Appendix A](#two-actor-theorems) states the theorems and propositions proved below.


**Proof of Theorem 1.** By continuity and the two inclusion conditions, $F=R^B\circ R^A$ is a continuous self-map of the nonempty compact convex set $K^A$. Brouwer’s theorem gives $x^*\in K^A$ with $F(x^*)=x^*$. Set $y^*=R^A(x^*)\in K^B$. Then $R^B(y^*)=x^*$, so $(x^*,y^*)$ is a deterrence equilibrium. Conversely every deterrence equilibrium gives a fixed point of $F$. $\square$

**Proof of Theorem 2.** By the chain rule, $DG(x)=I_n-M(x)$. At $x^*$ this matrix is nonsingular by (6). The inverse function theorem gives a neighborhood on which $G$ is one-to-one. Since $G(x^*)=0$, no other zero lies in that neighborhood. The correspondence in Theorem 1 transfers isolation to the equilibrium pair. $\square$

**Proof of Theorem 3.** The Gale–Nikaidô theorem states that a continuously differentiable map with a P-matrix Jacobian throughout a rectangle is injective there. Apply it to $G$, whose Jacobian is $I_n-M(x)$. Two distinct equilibria would give two distinct zeros of $G$, contradicting injectivity. For unbounded rectangles, any two candidate points lie in a bounded subrectangle, to which the same argument applies. $\square$

**Proof of Theorem 4.** Translate the fixed point to the origin, so the map is $h\mapsto M^*h+r(h)$, with $\|r(h)\|/\|h\|\to0$. If $\rho(M^*)<1$, there is a vector norm whose induced matrix norm satisfies $\|M^*\|<a<1$ (Horn and Johnson, 2013). For sufficiently small $h$, $\|r(h)\|\le(1-a)\|h\|/2$. Hence the translated map contracts distance to zero by a factor at most $(1+a)/2<1$. Iteration proves local asymptotic stability.

If $\rho(M^*)>1$, the discrete-time linearized instability theorem implies Lyapunov instability (Kuznetsov, 2004). Its hypotheses are met by the continuously differentiable map and an eigenvalue strictly outside the unit circle; invertibility of the entire Jacobian is not required. When all eigenvalues lie outside the unit circle, the inverse function theorem supplies a local inverse with derivative $(M^*)^{-1}$, whose spectral radius is below one. In an adapted norm this inverse contracts locally, so forward iteration expands until leaving a sufficiently small neighborhood. For mixed hyperbolic spectra the stable and unstable subspaces coexist, yielding the saddle classification (Theorem 6).

At unit spectral radius the linearization cannot generally decide stability: the scalar maps $h\mapsto h-h^3$ and $h\mapsto h+h^3$ have the same derivative 1 at zero but respectively attract and repel sufficiently small nonzero perturbations. These examples can be translated to an interior damage point. $\square$

**Proof of Theorem 5.** Convexity ensures that the segment between any $x,z\in K^A$ lies in $K^A$. By the fundamental theorem of calculus,

$$
F(x)-F(z)=\int_0^1M(z+t(x-z))(x-z)\,dt.
$$

Taking the induced norm gives $\|F(x)-F(z)\|\le c\|x-z\|$. The closed set $K^A$ is complete in this norm, and invariance makes $F$ a self-map. Banach’s theorem gives a unique fixed point and convergence from every feasible starting point. Iterating the inequality with $z=x^*$ gives the stated bound and the basin claim. $\square$

**Proof of Theorem 6.** The hyperbolic splitting of $M^*$ decomposes $\mathbb{R}^n$ into real invariant generalized eigenspaces $E^s\oplus E^u$ associated with eigenvalues of modulus below and above one. Their dimensions are $n_s$ and $n_u$. The local stable manifold theorem for maps gives a local invariant manifold tangent to $E^s$ at $x^*$, consisting locally of points that remain near and converge to the fixed point. This stable-manifold conclusion also holds for a noninvertible map. When $F$ is a local diffeomorphism, applying the theorem to the local inverse gives the unstable manifold tangent to $E^u$ (Hirsch, Pugh and Shub, 1977; Shub, 1987). If $n_u=1$, $n_s=n-1$. The codimension statement alone does not establish a global basin boundary. $\square$

**Proof of Proposition 1.** For $n=2$, take identical Jacobians $J^A=J^B=C$ with

$$
C=\begin{pmatrix}.4&.8\\.8&.4\end{pmatrix}.
$$

Both isolated coefficients are $.16<1$, but $C$ has eigenvalues $1.2,-.4$, so $C^2$ has eigenvalues $1.44,.16$. This disproves sufficiency. For necessity, take instead

$$
C=\begin{pmatrix}1.2&1.2\\-1.2&-1.1\end{pmatrix}.
$$

The isolated coefficients are $1.44,1.21>1$. The trace and determinant of $C$ are $.1,.12$; its discriminant is negative. Both eigenvalues have modulus $\sqrt{.12}$, so both eigenvalues of $C^2$ have modulus $.12<1$. For any $n>2$, append the block $.5I_{n-2}$ to each actor’s Jacobian; the extra composite eigenvalues are $.25$, leaving both counterexamples intact. These derivatives are feasible locally: choose a strictly positive equilibrium vector and affine responses with these derivatives in a sufficiently small neighborhood. If globally nonnegative responses are required, a smooth cutoff to the positive constant equilibrium vector outside that neighborhood preserves the derivatives. $\square$

**Proof of Proposition 2.** Define $G(x,\theta)=x-F(x;\theta)$. Its derivative in $x$ at the equilibrium is $I_n-M^*$, nonsingular by (6). The implicit function theorem (Rudin, 1976) gives a locally unique continuously differentiable branch $x^*(\theta)$. Differentiating $G(x^*(\theta),\theta)=0$ yields $(I_n-M^*)\partial_\theta x^*=\partial_\theta F$, and inversion gives (13). The other actor’s equilibrium follows by differentiating $R^A(x^*(\theta);\theta)$. $\square$

## Appendix C. The two-dimensional case

For $n=2$, let $M=J^B J^A$ be the block of $H_{\{B\}}H_{\{A\}}$ that returns a shock to A, as in (5). Write $T=\operatorname{tr}M$ and $\Delta=\det M$. At equilibrium, the characteristic polynomial of $M$ is $\lambda^2-T\lambda+\Delta$, so

$$
\lambda_{1,2}=\frac{T\pm\sqrt{T^2-4\Delta}}{2}.\tag{C.1}
$$

Writing $a_{ij}$ and $b_{ij}$ for the entries of the respective Jacobians gives

$$
T=a_{11}b_{11}+a_{22}b_{22}+a_{12}b_{21}+a_{21}b_{12},\tag{C.2}
$$

$$
\Delta=(a_{11}a_{22}-a_{12}a_{21})(b_{11}b_{22}-b_{12}b_{21}).\tag{C.3}
$$

The local uniqueness criterion is $1-T+\Delta\ne0$. The global P-matrix condition on a rectangular domain requires, at every feasible x,

$$
1-m_{11}>0,\qquad 1-m_{22}>0,\qquad1-T+\Delta>0.\tag{C.4}
$$

The Jury inequalities for strict linear stability are

$$
1-T+\Delta>0,\qquad1+T+\Delta>0,\qquad1-\Delta>0.\tag{C.5}
$$

These are equivalent to both eigenvalues lying strictly inside the unit circle. They suffice for nonlinear local asymptotic stability at a continuously differentiable interior equilibrium.

For comparative statics, the inverse appearing in Appendix A is

$$
(I_2-M^*)^{-1}=\frac{1}{1-T+\Delta}\begin{pmatrix}1-m_{22}&m_{12}\\m_{21}&1-m_{11}\end{pmatrix},\tag{C.6}
$$

where the entries, trace and determinant are evaluated at equilibrium.

**Classification.** Define $p=1-T+\Delta$ and $q=1+T+\Delta$. In two dimensions, the equilibrium types in Section 5 can be characterized by the following inequalities.

**Table C1. Two-dimensional equilibrium types**

| Type | Eigenvalue criterion | Trace–determinant criterion |
|---|---|---|
| Fully stable | Both moduli below one | $p>0$, $q>0$, $\Delta<1$ |
| Saddle | One below, one above one | $pq<0$ |
| Repeller | Both moduli above one | $\lvert\Delta\rvert>1$, $\Delta p>0$, $\Delta q>0$ |
| Critical | At least one unit modulus | $p=0$ or $q=0$ or $\Delta=1$, $\lvert T\rvert<2$ |

The saddle criterion follows from $pq=(1-\lambda_1^2)(1-\lambda_2^2)$. The repeller criterion follows by applying the Jury inequalities to the inverse matrix, whose trace and determinant are $T/\Delta$ and $1/\Delta$. A critical equilibrium with an additional expanding mode is unstable.

Complex eigenvalues arise when $T^2<4\Delta$ and have modulus $\sqrt{\Delta}$. The boundaries $p=0$, $q=0$, and $\Delta=1$ with $|T|<2$ correspond respectively to eigenvalues $+1$, $-1$, and a complex unit-modulus pair. These identify potential fold, period-doubling, and Neimark–Sacker bifurcations; additional nondegeneracy and parameter-crossing conditions are needed.

**Cross-dimensional stabilization and destabilization.** Consider first identical local Jacobians

$$
J^A=J^B=\begin{pmatrix}0.4&0.8\\0.8&0.4\end{pmatrix}.
$$

The isolated coefficients are both 0.16, whereas the composite eigenvalues are 1.44 and 0.16. The equilibrium is a saddle. Conversely, if

$$
J^A=J^B=\begin{pmatrix}1.2&1.2\\-1.2&-1.1\end{pmatrix},
$$

the isolated coefficients are 1.44 and 1.21, yet the composite eigenvalues both have modulus 0.12. The equilibrium is fully stable. These are illustrative local derivatives, not globally specified damage functions. The examples also extend to higher dimensions by adjoining independent contracting modes to both Jacobians.

**Quadratic specification.** With two input dimensions, the general quadratic response in Appendix A becomes

$$
R_i^j(x,y)=\alpha_i^j+\beta_{i1}^jx+\beta_{i2}^jy+\gamma_{i1}^jx^2+\gamma_{i2}^jy^2+\delta_i^jxy.\tag{C.7}
$$

There are 24 coefficients across two actors and two output dimensions. The marginal responses are $\beta_{i1}^j+2\gamma_{i1}^jx+\delta_i^jy$ and $\beta_{i2}^j+2\gamma_{i2}^jy+\delta_i^jx$. The worked example in Appendix A gives a concrete specification with positive linear coefficients, negative own-dimension quadratic coefficients, and a negative interaction term.

## Appendix D. Results for $N$ actors

**Existence and the equilibrium set.** For a compact convex product $K$, the continuous joint response $\mathcal R$ is a self-map, so Brouwer gives a fixed point. Let $X^{(r)}$ be the state after group $S_r$ moves. If $X^{(q)}=X^{(0)}$, each actor $i$ in $S_r$ has $x_i^{(r)}=x_i^{(q)}=x_i^{(0)}$ because that block is updated exactly once. Before its update the block also equals its starting value. Thus all intermediate states equal $X^{(0)}$, and every response equals its starting block. Conversely, a joint response fixed point is fixed by every group update.

**Derivative and local classification.** Differentiate the responses in the updated block rows and the identity in the other rows to obtain $DU_S$. At a joint equilibrium all intermediate states equal $X^*$, so the chain rule gives (G.2). The Lyapunov stability and manifold arguments in Appendix B apply to the chosen $\Phi$ with $m$ in place of $n$, using its full derivative. In particular, when $\rho(D\Phi(X^*))<1$, choose an induced norm contracting the linear part. The differentiable remainder is of smaller order than the deviation, so in a sufficiently small ball the nonlinear iterates stay near the fixed point and converge geometrically.

**Uniqueness, convergence and sensitivity.** Define $G(X;\theta)=X-\Phi(X;\theta)$. Its derivative in $X$ is $I_m-D_X\Phi$. Apply the inverse function theorem for local uniqueness, Gale–Nikaidô univalence for global uniqueness on a rectangle, and the implicit function theorem for (G.3). On a closed convex invariant set, integrate $D\Phi$ along the line segment between two points. The common norm bound gives $\|\Phi(X)-\Phi(Y)\|\le c\|X-Y\|$. Banach's theorem gives global convergence on that set. The schedules in (G.1) have identical fixed-point sets for each parameter value, so their locally unique smooth branches agree wherever both formulations are regular.

**Reduction to the two-actor derivative.** In state order $(D^A,D^B)$, the alternating update is $(R^B(R^A(D^A)),R^A(D^A))$. The two $H$ matrices in Section 3.3 give the block-triangular derivative

$$
J_{\rm round}=D\Phi_{A,B}(X^*)=H_{\{B\}}H_{\{A\}}=
\begin{pmatrix}
J^BJ^A & 0\\
J^A & 0
\end{pmatrix}.
\tag{D.1}
$$

The upper-left block is $M$ from (5). The full-state matrix has its eigenvalues plus $d$ zeros, where $d=n$ in the two-actor model. The zeros record that A overwrites the old $D^B$. The spectral radius is the same for both matrices.


### D.1 Why timing changes the paths in Figures 2 and 3

**The three-actor loop in Figure 2.** Suppose each actor has one outcome. Near equilibrium A responds to C with slope $a$, B to A with slope $b$, and C to B with slope $c$. All other slopes are zero. Under simultaneous updating, the characteristic polynomial is $\lambda^3-abc$, so the spectral radius is $|abc|^{1/3}$. Under the sequential order A, B, C, an initial deviation in C returns to C as $abc$ times that deviation after one round. The two other eigenvalues of the full-round derivative are zero because the round overwrites the old A and B moves. If $a=b=c=1.1$, the simultaneous spectral radius is $1.1$ and the sequential spectral radius is $1.331$. The equilibrium is unstable under both timing rules. Every reciprocal two-actor product is zero, so a test confined to pairs would miss the source of instability.

**The timing comparison in Figure 3.** Stack the players’ deviations as $(x_A,x_B,x_C)$. Each player's response is $-0.6$ times the sum of its two rivals' deviations. The simultaneous update $H_{\{A,B,C\}}$ has zero diagonal entries and every off-diagonal entry is $-0.6$. Its eigenvalues are $-1.2,0.6,0.6$. A common deviation therefore changes sign each period and grows in magnitude. For the sequential order A, B, C, the derivative from (G.2) is
$$
J_{\rm round}=H_{\{C\}}H_{\{B\}}H_{\{A\}}=\begin{pmatrix}
0&-0.6&-0.6\\
0&0.36&-0.24\\
0&0.144&0.504
\end{pmatrix}.
$$
Its characteristic polynomial is $\lambda(\lambda^2-0.864\lambda+0.216)$. The two nonzero eigenvalues are complex conjugates of modulus $\sqrt{0.216}\approx0.465$. Thus the common fixed point is stable with sequential updates and unstable with simultaneous updates. Figure 3 plots the norm of each deviation divided by the norm of the initial shock.

### D.2 Conditions for the general model


Let $K=\prod_i K_i$ be the feasible state space and suppose each actor's response stays in $K_i$ whenever $X\in K$. The following results apply to every schedule in (G.1), with $\Phi$ denoting the full-round map.

- **Existence.** If each $K_i$ is nonempty, compact and convex and responses are continuous, there is a joint equilibrium.
- **Uniqueness.** If $I_m-D\Phi(X^*)$ is nonsingular at an interior equilibrium and $\Phi$ is continuously differentiable nearby, the equilibrium is locally unique. On a rectangular feasible domain, a sufficient condition for global uniqueness is that $I_m-D\Phi(X)$ be a P-matrix throughout the domain, with $\Phi$ continuously differentiable on a neighborhood of the domain.
- **Global convergence.** On a nonempty closed convex invariant set, a uniform bound $\sup_X\|D\Phi(X)\|\le c<1$ in a common induced norm gives a unique equilibrium on that set and convergence from every point in it. More generally the basin is $\{X_0:\Phi^k(X_0)\to X^*\text{ as }k\to\infty\}$ within the feasible domain, so it depends on the specified timing.
- **Comparative statics.** For a smooth, regular equilibrium branch and a parameter $\theta$, differentiating $X^*=\Phi(X^*;\theta)$ gives
  $$
  \frac{\partial X^*}{\partial\theta}
  =(I_m-D_X\Phi(X^*;\theta))^{-1}D_\theta\Phi(X^*;\theta).
  \tag{G.3}
  $$
  Different schedules give the same derivative wherever their equilibrium equations are regular and describe the same branch.

For a quadratic specification, let $w_i$ collect the inputs observed by actor $i$. Each component can be written $R_{i,k}=\alpha_{i,k}+\beta_{i,k}^{\top}w_i+w_i^{\top}Q_{i,k}w_i$, with $Q_{i,k}$ symmetric. Its gradient in $w_i$ is $\beta_{i,k}+2Q_{i,k}w_i$. Selecting the columns for each actor's input populates the appropriate Jacobian block. The entries can have either sign and vary with the point of evaluation.

## References

Berman, E., P. B. Khadka, D. Klinenberg, and E. F. Klor (2026). Deterrence Through Response Curves: An Empirical Analysis of the Gaza-Israel Conflict. Working paper, July.

Border, K. C. (1985). Fixed Point Theorems with Applications to Economics and Game Theory. Cambridge University Press.

Gale, D., and H. Nikaidô (1965). The Jacobian matrix and global univalence of mappings. Mathematische Annalen, 159, 81–93. doi:10.1007/BF01360282.

Hirsch, M. W., C. C. Pugh, and M. Shub (1977). Invariant Manifolds. Lecture Notes in Mathematics 583. Springer.

Horn, R. A., and C. R. Johnson (2013). Matrix Analysis, 2nd ed. Cambridge University Press.

Kuznetsov, Y. A. (2004). Elements of Applied Bifurcation Theory, 3rd ed. Springer.

Rudin, W. (1976). Principles of Mathematical Analysis, 3rd ed. McGraw-Hill.

Shub, M. (1987). Global Stability of Dynamical Systems. Springer.

Trefethen, L. N., and M. Embree (2005). Spectra and Pseudospectra: The Behavior of Nonnormal Matrices and Operators. Princeton University Press.
