---
title: "Multidimensional Deterrence Curves"
subtitle: "Strategic Adjustment with Multiple Actors and Outcomes"
author:
  - 'Danny Klinenberg`\tabularnewline[4pt]{\small\shortstack[c]{University of California Institute\\on Global Conflict and Cooperation}}`{=latex}'
  - 'Eli Berman`\tabularnewline[4pt]{\small\shortstack[c]{Department of Economics\\UC San Diego}}`{=latex}'
  - 'Esteban Klor`\tabularnewline[4pt]{\small\shortstack[c]{Department of Economics\\Hebrew University of Jerusalem}}`{=latex}'
author-meta: "Danny Klinenberg; Eli Berman; Esteban Klor"
date: December 24, 2026
block-headings: true
colorlinks: true
linkcolor: blue!60!black
urlcolor: blue!60!black
abstract: |
  Deterrence curves characterize equilibrium and adjustment by describing how each actor responds to the harm it experiences. We extend the scalar framework to any finite number of actors and outcomes. The product of the update Jacobians gives the derivative of a full round and reduces to the familiar slope product with two alternating actors and one outcome. Cross-outcome feedback can overturn the stability conclusions from separate scalar curves. Move schedules under which every actor updates once share the same equilibria and regularity conditions. Away from the unit circle, attraction versus instability is invariant across schedules when all marginal responses are nonnegative. With signed responses, the classification can change. The framework distinguishes contracting directions that mix outcomes from the damage levels that define complete or selective deterrence. French retail fuel pricing illustrates the method. Including cross-fuel responses increases fitted persistence in most market-months with matched fixed points.
header-includes:
  - |
    ~~~{=latex}
    \usepackage{setspace}
    \usepackage{pdfpages}
    \usepackage{needspace}
    \newcommand{\DraftHeader}{{\small\sffamily\bfseries\color{black!70}DRAFT}}
    \makeatletter
    \let\original@ps@plain\ps@plain
    \def\ps@plain{%
      \original@ps@plain
      \def\@oddhead{\hfil\DraftHeader}%
      \let\@evenhead\@oddhead
    }
    \makeatother
    \AtBeginDocument{\pagestyle{plain}\doublespacing\hypersetup{bookmarksdepth=3}}
    ~~~
---

**JEL classifications** C62, C63, L13, L81\
**Keywords** deterrence curves, strategic responses, equilibrium stability, move schedules\
[Works Cited](#works-cited)

*Draft status.* The empirical application and appendices have yet to be thoroughly vetted. [Appendix A](#two-actor-theorems) and [Appendix B](#two-actor-proofs) are pending author validation.[^ai-disclosure]

[^ai-disclosure]: **AI disclosure.** In December 2026, OpenAI’s ChatGPT and Codex assisted with drafting, derivations, and illustrative figures. On December 20 and 22, Codex used GPT-6 to help develop the fuel application and profit appendix, including code for action histories, quote benchmarks, and pooled estimates. On December 23, Codex used GPT-6 to restructure the manuscript and check reported quantities against saved estimates. Codex also assisted with the theory referee revisions and numerical checks. The authors are responsible for the manuscript.

\newpage

## 1. Introduction {#introduction}

When one actor responds to harm, the consequences of its response become inputs to the next actor's decision. The resulting chain can die out or amplify a disturbance. [Berman et al. (2026)](#ref-berman) study this process in the Gaza–Israel conflict using two alternating deterrence curves. Each actor responds to the damage it experiences, and the intersection of the two curves gives an equilibrium. Near that point, the product of the two slopes measures how much of a disturbance returns after one round.

Real interactions may involve several kinds of harm and more than two actors. A response to harm in one dimension can change an outcome in another. A third actor's response can return a disturbance to its origin even when there is little direct feedback between any two actors. The order in which actors move determines which responses can be transmitted within a round. These features raise a common question. How should we combine individual response curves to determine the equilibrium and stability of the full interaction?

We extend the response-curve framework to any finite number of actors and outcomes. Each actor is represented by a response function into its own block of outcomes. It may choose a common move observed by all rivals or separate moves directed at different rivals. A schedule divides a round into ordered groups of actors that update together. The Jacobian of each update records the derivatives of the actors who move and carries forward the values of the actors who wait. The ordered product of these matrices gives the derivative of the full round, and its eigenvalues determine local stability away from the unit-circle boundary. We show explicitly how this construction reduces to the original slope product with two alternating actors and one outcome.

The extension separates two properties of deterrence. The fixed point determines the levels of harm across actors and outcomes. Local stability describes what happens after a small disturbance to those levels. The schedules studied here have the same fixed points when every actor updates once, but a common equilibrium can attract under one schedule and repel along some directions under another. Even when each bilateral system contracts, a response chain involving additional actors can destabilize the full system. Contracting directions can also involve several outcomes at once, which matters for interpreting partial stability.

The system-level insight has a precedent in Cournot adjustment. [Theocharis (1960)](#ref-theocharis) shows how adding firms can destabilize a market under simultaneous adjustment. [Fisher (1961)](#ref-fisher), [Hahn (1962)](#ref-hahn), and [Al-Nowaihi and Levine (1985)](#ref-alnowaihi) study how stability depends on the adjustment process and its assumptions. Our contribution is to make that system-level analysis operational for deterrence across several dimensions of harm. A scalar test on each outcome can miss amplification or contraction even with two actors. We show how to use the same response derivatives to identify adjustment modes across outcomes and actors under any once-per-round schedule.

We illustrate the method with 286,185 timestamped brand actions in French retail fuel markets. Diesel and E10 give two outcomes and local brand rosters vary across markets. We estimate the individual response slopes, test for cross-fuel responses, and use the estimated Jacobians to assess market-level adjustment. The fitted cross-fuel slopes are positive on average, and removing those terms lowers estimated persistence in most market-months with matched fixed points. This example uses posted price changes and illustrates the steps from observed moves to equilibrium and stability.

[Sections 2](#framework) and [3](#properties) develop the theory, starting from the scalar case. [Section 4](#fuel-application) works through the pricing example, including the inference on individual response channels and the application of the stability test. [Appendices A](#two-actor-theorems), [B](#two-actor-proofs), [C](#two-dimensional-case), and [D](#general-actor-results) give the formal results, proofs, and examples.

## 2. The response-curve framework {#framework}

### 2.1 Two actors and one outcome {#scalar-response}

Let $D_a^j$ be the damage suffered by actor $j$ immediately after action $a$. Actor A moves at $a$ in response to $D_{a-1}^A$. Actor B responds at $a+1$. A *round* is one pass through the move schedule, with each actor updating once.

$$
D_a^B=R^A(D_{a-1}^A),\qquad
D_{a+1}^A=R^B(D_a^B)=R^B\bigl(R^A(D_{a-1}^A)\bigr).
$$

The two curves intersect at $(D^{A*},D^{B*})$ when each actor’s choice reproduces the other’s input. To see why slopes govern stability, start slightly away from this intersection. A’s slope converts the initial deviation into a change in damage to B. B’s slope converts that change back into a deviation in damage to A. The factor multiplying the original deviation to first order is $(R^B)'(D^{B*})(R^A)'(D^{A*})$. [Berman et al. (2026, Section 2.2)](#ref-berman) obtain contraction when

$$
\left|(R^B)'(D^{B*})(R^A)'(D^{A*})\right|<1.
$$

[Figure 1](#reciprocal-response-figure) holds the intersection fixed and changes a slope. The successive responses return toward the equilibrium in the left panel and move away in the right panel.

~~~{=latex}
\par\noindent\begin{minipage}{\linewidth}
\phantomsection\label{reciprocal-response-figure}
~~~

![Reciprocal response curves with paths returning to or moving away from the same intersection.](research/theory/figures/two-player-response-curves.png){width=94% fig-alt="The two panels share an equilibrium. In the left panel successive responses converge to it. In the right panel they diverge."}

~~~{=latex}
\begin{singlespace}\itshape\let\emph\textit
~~~

**Figure 1. The same equilibrium can be stable or unstable.** *Illustrative model.* Solid teal is A’s response, dashed rust is B’s response, and the arrows trace successive moves. A’s slope is 1.2 in both panels. B’s slope is 0.5 on the left and 1.1 on the right, giving full-round slopes of 0.6 and 1.32.

~~~{=latex}
\end{singlespace}
\end{minipage}\par
~~~

### 2.2 Generalizing the theory

Keep both damage levels in the state, ordered as $(D^A,D^B)$. At $a$, actor A changes $D_a^B$ and leaves $D_a^A=D_{a-1}^A$. The Jacobian $H_{\{A\}}$ records how each quantity after the move varies with each quantity before the move.

$$
H_{\{A\}}=
\begin{pmatrix}
\dfrac{\partial D^A_a}{\partial D^A_{a-1}} &
\dfrac{\partial D^A_a}{\partial D^B_{a-1}}\\[5pt]
\dfrac{\partial R^A(D^A_{a-1})}{\partial D^A_{a-1}} &
\dfrac{\partial R^A(D^A_{a-1})}{\partial D^B_{a-1}}
\end{pmatrix}
=\begin{pmatrix}1&0\\(R^A)'(D^A_{a-1})&0\end{pmatrix}.
$$

The $1$ carries $D^A$ forward. The zero column shows that any variation in the previous $D^B$ disappears when A replaces it. At $a+1$, B carries $D^B_a$ forward and changes $D^A_{a+1}=R^B(D^B_a)$. Write $J^A=(R^A)'(D^{A*})$ and $J^B=(R^B)'(D^{B*})$ at equilibrium. In the product, A’s update acts first and therefore appears on the right.

$$
J_{\mathrm{round}}=H_{\{B\}}H_{\{A\}}
=\begin{pmatrix}0&J^B\\0&1\end{pmatrix}
 \begin{pmatrix}1&0\\J^A&0\end{pmatrix}
=\begin{pmatrix}J^BJ^A&0\\J^A&0\end{pmatrix}.
$$

The eigenvalues are $J^BJ^A$ and zero. Keeping the full state adds one direction that is overwritten in the first move. Requiring both eigenvalues to lie inside the unit circle recovers the scalar slope condition exactly.

### 2.3 Two actors and several outcomes {#two-actor-vector}

Let the damage suffered by actor $j$ have $n$ components.

$$
D^j=(D_1^j,\ldots,D_n^j)^\top\in\mathbb R_+^n.\tag{1}
$$

The response curves now take vectors into vectors.

$$
D^B=R^A(D^A),\qquad D^A=R^B(D^B).\tag{2}
$$

At equilibrium, A's move determines the damage to B, and B's response reproduces the damage to A.

$$
D^{B*}=R^A(D^{A*}),\qquad D^{A*}=R^B\bigl(R^A(D^{A*})\bigr).\tag{3}
$$

Each response has a Jacobian

$$
J_{k\ell}^j(D^j)=\frac{\partial R_k^j(D^j)}{\partial D_\ell^j}.\tag{4}
$$

Rows index outcomes the actor generates and columns index outcomes it experiences. Diagonal elements measure same-outcome responses. Off-diagonal elements measure cross-outcome responses. Either type of derivative can have either sign. In state order $(D^A,D^B)$, the scalar entries become $n\times n$ blocks evaluated at equilibrium.

$$
H_{\{A\}}=\begin{pmatrix}I_n&0\\J^A&0\end{pmatrix},
\quad H_{\{B\}}=\begin{pmatrix}0&J^B\\0&I_n\end{pmatrix},
\quad J_{\mathrm{round}}=\begin{pmatrix}J^BJ^A&0\\J^A&0\end{pmatrix}.\tag{5}
$$

The spectrum consists of the eigenvalues of $M=J^BJ^A$ together with $n$ additional zeros. Cross-outcome derivatives enter the product even when the marginal responses along each individual outcome would predict contraction on their own. [Appendix B](#two-actor-proofs) gives counterexamples in both directions. [Appendix C](#two-dimensional-case) gives the two-outcome trace and determinant conditions.

### 2.4 Any number of actors and outcomes

There are $N\geq2$ actors, each with a move vector $x_i$. The full state is $X=(x_1,\ldots,x_N)$ and has dimension $m=\sum_i m_i$, where $m_i$ is the length of actor $i$’s move vector. When each actor chooses a common $d$-vector, $m=Nd$. If each actor directs a separate $d$-vector to every rival, $m=N(N-1)d$. Let $R_i(X;s)$ be actor $i$’s response at background conditions $s$, which we hold fixed within a round.

In a deterrence application, let $D^i=g_i(X)$ be the damage suffered by actor $i$. For instance, if $z^{ji}$ is the harm actor $j$ inflicts on $i$ and the components are comparable across senders, we can specify $g_i(X)=\sum_{j\ne i}z^{ji}$. If responses depend on who inflicted the harm, $g_i$ can retain a separate block for each sender. When the response depends on $X$ through damage alone, write $R_i(X;s)=r_i(g_i(X);s)$. The marginal response to actor $j$’s move is then $D_D r_i(g_i(X);s)D_{x_j}g_i(X)$. In the two-actor setup, each actor’s damage is simply the other actor’s move as measured in inflicted damage. The pricing application instead specifies responses directly in terms of observed moves.

A move schedule partitions the actors into ordered groups $S_1,\ldots,S_q$. Given the incoming state, all members of group $S_r$ update simultaneously using that state. Other actors carry their values forward. Write $U_{S_r}$ for that operation. The round map is

$$
X^{(0)}=X,\qquad X^{(r)}=U_{S_r}(X^{(r-1)}),\quad
\Phi(X;s)=X^{(q)}.
\tag{6}
$$

One group containing everyone gives the simultaneous response map $\mathcal R(X;s)$. Singleton groups give sequential moves. A response equilibrium satisfies $x_i^*=R_i(X^*;s)$ for all $i$. Because each actor updates exactly once, every schedule in this class has the same fixed points. If the state returns to itself after a round, each block must have reproduced its starting value at its sole update. It follows that the intermediate states were all $X^*$. [Appendix D](#general-actor-results) proves this and shows how to add earlier actions to the state.

Write $B=D_X\mathcal R(X^*;s)$ for the joint response Jacobian and $B_{ij}=D_{x_j}R_i(X^*;s)$ for its $m_i\times m_j$ block. To form $H_S=DU_S(X^*)$, insert $(B_{i1},\ldots,B_{iN})$ in block row $i$ if $i\in S$. Use the corresponding identity rows for actors who wait. The chain rule gives

$$
J_{\mathrm{round}}=D_X\Phi(X^*;s)=H_{S_q}\cdots H_{S_1}.
\tag{7}
$$

After $k$ rounds, the first-order propagation of an initial deviation $\Delta X_0$ is $J_{\mathrm{round}}^k\Delta X_0$. With a single simultaneous update, this is ordinary iteration of the joint response Jacobian. With several groups, the multiplication allows a later mover’s response to incorporate all earlier moves in the round.

For example, give three actors one outcome each. Let A respond to C, B to A, and C to B with slopes of $1.1$, and give each reverse link a slope of $0.2$. Each pair in isolation has a reciprocal slope product of $0.22$ and contracts. If all three actors move together, a common deviation is multiplied by $1.3$ each round and grows. [Appendix D.1](#schedule-examples) separates this effect of adding feedback channels from the effect of changing the move schedule.

## 3. Equilibrium and its interpretation {#properties}

### 3.1 Existence, computation, and local stability {#local-stability}

Continuity and invariance of a nonempty compact convex feasible set are sufficient for a fixed point. For an affine joint response $\mathcal R(X;s)=c+B X$, where $c$ stacks the intercepts and $B$ stacks the slopes, an invertible $I_m-B$ gives $X^*=(I_m-B)^{-1}c$, provided the solution lies in the feasible set. With nonlinear responses we solve $\mathcal R(X;s)-X=0$ and evaluate the derivatives separately at each solution. The residual derivative $I_m-D_X\mathcal R$ governs whether a solution is regular. The response derivative in (7) governs adjustment around that solution. An overwritten state can yield a zero eigenvalue of $J_{\mathrm{round}}$ while the equilibrium remains regular.

**Proposition (local adjustment).** Suppose the round map is continuously differentiable near an interior equilibrium. If $\rho(J_{\mathrm{round}})<1$, the equilibrium is locally asymptotically stable. If $\rho(J_{\mathrm{round}})>1$, it is unstable. At $\rho(J_{\mathrm{round}})=1$, the linear test is generally inconclusive.

For the first claim, choose an induced norm in which the operator norm of $J_{\mathrm{round}}$ is strictly less than one. Continuity gives a strict bound in a small neighborhood, and repeated rounds contract toward the fixed point. For the second claim, an expanding mode grows within a cone of nearby perturbations even if the Jacobian is singular. [Appendix B](#two-actor-proofs) gives both arguments. A global convergence claim requires further restrictions, such as a uniform contraction bound on an invariant domain. Multiple roots can have different local stability and basins of attraction.

Even at an attracting equilibrium, damage can rise temporarily after a shock ([Trefethen, 1997](#ref-trefethen)). For a horizon of $K$ rounds, $\max_{0\le k\le K}\|J_{\mathrm{round}}^k\|$ measures the largest linear amplification over unit perturbations in a chosen norm. The norm should specify the relative units of different outcomes. For instance, with two equally scaled outcomes and the Euclidean norm, the simultaneous derivative $\bigl(\begin{smallmatrix}0&2\\.2&0\end{smallmatrix}\bigr)$ has radius $\sqrt{0.4}$ but doubles a disturbance initially confined to the second coordinate in one round.

The state used for classification matters. In the alternating example in [Section 2.3](#two-actor-vector), the first move ignores the previous damage to B. The reduced round map acts on damage to A alone and has derivative $M$. Its spectrum omits the $n$ zeros due to this discarded input. More generally, when the round depends only on a projection of the incoming coordinates, we can classify the reduced dynamics on those coordinates. [Appendix D.3](#state-and-boundaries) gives the criterion. In the absence of an exact reduction, Table 1 applies in the full state space, including zero eigenvalues.

\Needspace{19\baselineskip}

**Table 1. Equilibrium classification in the stated state space**

| Classification | Eigenvalue moduli | Local implication |
| --- | --- | --- |
| Fully stable | All below one | All sufficiently small disturbances eventually die out. |
| Partially stable (saddle) | Some below and some above one, none on the unit circle | Disturbances on the stable manifold die out. Others can escape. |
| Fully unstable (repeller) | All above one | Any nonzero disturbance sufficiently close to the equilibrium eventually leaves a small neighborhood. |
| Critical | Some equal to one, none above one | The linear test is inconclusive. Higher-order terms determine whether disturbances return, persist, or grow. |
| Critical and unstable | Some equal to one and some above one | The expanding modes establish instability. |

At a critical equilibrium, the cubic term can decide the outcome. The maps $z\mapsto z-\tfrac12 z^3$, $z\mapsto z+\tfrac12 z^3$, and $z\mapsto z$ have the same derivative at zero. For small deviations they yield return, divergence, and persistence, respectively.

Partial stability refers to modes of the system, which can mix actors and outcomes. A contracting mode aligned with one outcome implies first-order decay of disturbances confined to that mode even if other disturbances grow. Complete and selective deterrence describe equilibrium levels of $D^i=g_i(X^*)$. Complete deterrence means all damage coordinates are zero. Selective deterrence means some are zero and others are positive.

**Boundary equilibria.** For nonnegative state coordinates with smooth raw responses floored at zero, suppose each zero equilibrium coordinate has a strictly negative raw response. Nearby trajectories reach the face with those coordinates zero after one round, and that face is locally invariant. The same spectral test applies to the derivative on the remaining free coordinates. If all coordinates are pinned, nearby feasible states return in one round. A zero raw response at a zero coordinate requires a one-sided analysis. [Appendix D.3](#state-and-boundaries) gives the argument.

This result applies when the constrained damage coordinates are represented in the state, as in the alternating damage model. If zero damage is instead the preimage $g_i(X)=0$ in move space, stability must be assessed for the feasible move dynamics near that set.

### 3.2 Equilibrium comparative statics and move order {#equilibrium-comparative-statics}

Along a regular equilibrium branch, the inverse of $I_m-B$ maps a direct response change into the total equilibrium change, an application of the correspondence analysis of [Samuelson (1947)](#ref-samuelson) and [Dixit (1986)](#ref-dixit). To see why regularity is shared across schedules, order the blocks of $B$ by update group. Let $L$ contain the blocks strictly below the group diagonal and let $U=B-L$. A perturbed group responds to revised values of earlier groups and incoming values of its own and later groups. Thus $\Delta X^+=L\Delta X^++U\Delta X$, and

$$
J_{\mathrm{round}}=(I_m-L)^{-1}U,\qquad
I_m-J_{\mathrm{round}}=(I_m-L)^{-1}(I_m-B).
$$

Since $L$ is strictly block lower triangular, $\det(I_m-L)=1$. Thus $\det(I_m-J_{\mathrm{round}})=\det(I_m-B)$ for any once-per-round schedule. These schedules share the regular equilibrium branch and its comparative statics. The simultaneous linearization is Jacobi-type and the successive updates are Gauss–Seidel-type, with derivatives within each group evaluated at its incoming state ([Stein and Rosenberg, 1948](#ref-stein), [Varga, 2000](#ref-varga)).

**Nonnegative marginal responses.** If $B$ is entrywise nonnegative, then any once-per-round schedule has $\rho(J_{\mathrm{round}})\le\rho(B)$ when $\rho(B)<1$, equality when $\rho(B)=1$, and $\rho(J_{\mathrm{round}})\ge\rho(B)$ when $\rho(B)>1$. The bounds are strict away from zero and one when $B$ is irreducible and $L\ne0$. Thus opposite conclusions of the strict spectral tests across schedules require at least one negative marginal response. Also, for nonnegative $B$, the radius of any principal subsystem under simultaneous updating is at most $\rho(B)$. [Appendix D.2](#schedule-comparisons) proves the schedule result and explains the implications for bilateral tests.

Even when schedules give the same classification, their rates are measured per round. With two actors and no own-state responses, the simultaneous radius squared equals the sequential radius in either order. This is an exact conversion because simultaneous updates traverse the same two links in two waves. For larger systems with several feedback paths, a round has no single transmission count. If the schedules have fixed durations $\tau$, their rates per unit of clock time are $\rho(J_{\mathrm{round}})^{1/\tau}$ in the chosen time unit. The examples in [Appendix D.1](#schedule-examples) distinguish a difference in round length from a change in classification.

\Needspace{7\baselineskip}

## 4. Worked application to French retail fuel markets {#fuel-application}

The framework requires a choice of actors and outcomes, evidence on the sequence of actions, and a response function for each actor. We illustrate these steps with retail fuel pricing. We treat local brands as the actors and signed diesel and E10 cuts as their outcomes. The timing of postings lets us construct rival histories and compare stability under alternative update schedules. A fixed point is a pattern of cuts that the fitted responses reproduce. Repeating a nonzero cut from each successive quote implies price drift. Stationary price equilibria instead come from the level model in [Appendix E.4](#price-levels-and-cuts).

### 4.1 Pricing interpretation {#pricing-interpretation}

Dynamic models show how move timing can sustain price cycles ([Maskin and Tirole, 1988](#ref-maskin)). Empirical studies distinguish cycles from sticky or cost-based pricing and examine price leadership ([Noel, 2007](#ref-noel), [Lewis, 2012](#ref-lewis)). Upstream cost changes also pass through to retail fuel prices and can lead stations to move in the same direction ([Borenstein, Cameron, and Gilbert, 1997](#ref-borenstein)). The two-fuel application uses posted moves to estimate how adjustment travels across products and rivals.

For a firm setting a vector of prices $p_i$, let $\pi_i(p_i,p_{-i};z)$ be current profit with demand and cost shifters $z$. Suppose the firm chooses an interior best response at an update, taking other prices as given. Let $K_i=D^2_{p_i p_i}\pi_i$ be the own-price Hessian and $C_{ij}=D^2_{p_i p_j}\pi_i$ the effect of rival $j$’s prices on $i$’s marginal profits. Differentiating the first-order condition gives the best-response block $-K_i^{-1}C_{ij}$. A cross-fuel coefficient can reflect either a cross-fuel effect on marginal profit or interaction among the firm’s own prices through $K_i^{-1}$.

For smooth profit and fixed price references, the first-order expansion yields local linear responses in signed cuts. Second-order terms yield squares and products of rivals’ moves, including interactions across distinct rivals. [Appendix E](#profit-best-responses) derives both expansions and gives a demand example in which the additive quadratic used below is exact. The restriction that rival contributions enter additively, and the use of equal rival weights, enter the empirical specification separately.

### 4.2 Data {#data}

\Needspace{5\baselineskip}

#### 4.2.1 Source and measurement

The national archive contains 64,836,657 original price records and 19,522 station identifiers across the 20 annual files from January 2007 through December 6, 2026. The posted prices cover six fuel grades. We focus on Gazole (diesel) and SP95-E10 (E10 gasoline), using the original local posting clocks. The price ledger harmonizes units and retains unchanged postings, which can corroborate a quote without constituting a move. When multiple values disagree at the same station, fuel and clock, we flag the quote as ambiguous. The original records, including station metadata and stockout and closure declarations, remain traceable to the annual source files. [French government fuel-price archive](https://www.prix-carburants.gouv.fr/rubrique/opendata/)

\Needspace{11\baselineskip}

**Table 2. Source variables and their use**

| Source field or record | Use in the analysis |
| --- | --- |
| Station ID, latitude, longitude, address, municipality and postcode | Link outlet records and construct geographic markets. |
| Fuel ID and grade, local posting clock, raw price | Identify diesel and E10, order reported changes, and express levels and changes in common units. |
| Stockout and closure records, including available clocks | Preserve source declarations for coverage audits. |
| Station hours, services and other XML metadata | Preserve source records for replication. |
| Station name, brand and matched coordinates from the external directory | Assign local brand labels to matched outlets. |

The source data distinguish stations by ID, while the actors in our analysis are local brand labels. We assign labels using a December 2026 station directory from Chiffrex and OpenStreetMap. Matches require a unique label by station ID and coordinates within 250 meters. The mapping is retrospective. It does not observe past changes in affiliation or whether the station operator, a franchisee, or a central office controls the price. [Station-name and brand directory](https://www.data.gouv.fr/datasets/referentiel-des-noms-et-enseignes-de-stations-service-enrichi-par-openstreetmap/)

\Needspace{5\baselineskip}

#### 4.2.2 Geographic markets and action construction

A market is anchored by two stations with different brand labels. The stations must be mutual nearest neighbors and between 0.3 and 3 kilometers apart. Each endpoint’s next closest neighbor must be at least one kilometer farther away than its partner. We form markets by calendar month and require an eligible outlet to have usable diesel and E10 prices on at least ten dates per fuel. We add eligible outlets within three kilometers of the anchor midpoint. A station qualifying for several markets joins the nearest midpoint, with anchor stations assigned to their own market. The pair identifies the recurring geographic market. The roster of eligible brands may vary across months. The screen favors separable local markets with regular reporting.

Within a market-month, we group consecutive station price changes by the same brand when no rival intervenes and the gap between successive postings is at most two hours. For each fuel we sum the changes, divide by the number of eligible outlets of that brand, and sign the result as a cut in cents per liter. A fuel with no eligible change in a recorded action contributes zero. For example, if one of two eligible outlets cuts diesel by four cents and leaves E10 unchanged, the brand’s action is $(2,0)$. Each action retains its start and end clocks and a crosswalk to the station records. Brands tied at the same reported clock have separate rows and share the incoming history. Posting clocks order actions where they differ. Decision times and what rivals observed remain unmeasured.

The resulting panel spans August 2, 2010 to November 30, 2026. It contains 286,185 actions from 500,869 station–fuel changes at 1,047 stations, representing 44 brand labels and 385 distinct anchors. About three quarters of actions occur from 2022 onward. Of the recorded actions, 184,324 change both fuels and 29,575 occur at cross-brand tied clocks.

\Needspace{10\baselineskip}

**Table 3. Recorded actions by market-month roster size**

| Brands present | Market-months with actions | Brand actions |
| ---: | ---: | ---: |
| 2 | 4,430 | 143,981 |
| 3 | 1,167 | 62,912 |
| 4 | 483 | 46,911 |
| 5–7 | 285 | 32,381 |
| Total | 6,365 | 286,185 |

\Needspace{5\baselineskip}

#### 4.2.3 Episodes, timing, and comparable quotes {#episodes-and-quotes}

An episode ends at a new market-month or after a gap of more than 24 hours between action groups. The two-hour rule defines the unit of observation. The 24-hour rule governs which earlier moves can enter the response history. To inform that choice, we compare whether a rival moves next after a recorded action with whether a rival moves next at the same local clock in the same market one week earlier or later. Under the primary quote-coverage screen, the next-rival probability is 1.31 percentage points higher in the two-to-six-hour window (pointwise 95 percent market-bootstrap interval 0.80–1.87). At longer lags the comparison is sensitive to the coverage rule, and a six-hour episode leaves too few complete histories for the three-brand benchmark. We use six hours for the fast-reply comparison and check sensitivity to a 48-hour episode.

There are 176,876 strictly ordered adjacent transitions between different brands, including 38,488 within two hours. For the cheapest-rival measure we use the lowest rival brand mean price for each fuel, excluding the responding brand. Each eligible outlet among the rival brands must have a valid quote from the preceding 24 hours at the relevant boundary. Among adjacent transitions within two hours, we can calculate the cheapest rival brand price both before and after the initiating move for 16,973 diesel and 15,915 E10 observations. In 5,683 and 5,086 cases, respectively, the initiating brand’s mean price changes while the cheapest rival price stays the same. Those cases give the two price signals different empirical content.

### 4.3 Estimation {#estimation}

\Needspace{5\baselineskip}

#### 4.3.1 Response curves with varying rival rosters {#roster-estimation}

Index a market-month by $m$, its anchor by $b(m)$, and its brand roster by $\mathcal I_m$. The dependent variable $y_{ima}$ is responding brand $i$’s two-fuel cut at recorded action $a$. For a present rival $j$, $x_{jma^-}=(d_{jma^-},e_{jma^-})^\top$ is its latest usable move before the action group. Let $o_{jma}$ indicate that the earlier move is observed, belongs to the episode, and ended at most 48 hours earlier. Set $w_{ijm}=1/(|\mathcal I_m|-1)$ for all present rivals. The vector $z_{ma}$ contains weekday indicators and two time-of-day harmonics. Define $\phi(d,e)=(d,e,d^2,e^2,de)^\top$. We fit

$$
\begin{aligned}
y_{ima}={}&\alpha_{i,b(m)}+\Gamma z_{ma}+\eta_i q_{ima}\\
 &+\sum_{\substack{j\in\mathcal I_m\setminus\{i\}\\o_{jma}=1}}
 w_{ijm}\Theta_{ij}\phi(x_{jma^-})+\varepsilon_{ima},\\
q_{ima}={}&\sum_{j\in\mathcal I_m\setminus\{i\}}w_{ijm}(1-o_{jma}).
\end{aligned}
\tag{8}
$$

Each row of the $2\times5$ coefficient matrix $\Theta_{ij}$ represents one responding fuel. The brand-by-anchor intercept $\alpha_{i,b(m)}$ allows different local baselines. If A faces B alone, B gets full weight. If A faces B and C, each gets half weight. When C belongs to the roster but lacks a usable move and B’s is observed, B retains its half weight and $q_{ima}$ equals one-half. A brand outside the roster contributes neither a response term nor a missing-history indicator. This lets all recorded actions enter the fit even when some rival histories are incomplete.

We estimate the directed response matrices across markets with partial pooling. In $\Theta_{ij}=\Theta_0+A_i+C_j+D_{ij}$, $\Theta_0$ is the common response and the remaining terms are departures for the responding brand, rival brand, and directed pair. With fitted values from (8) on training actions $\mathcal A$, the objective is

$$
\sum_{(i,m,a)\in\mathcal A}\|y_{ima}-\widehat y_{ima}\|^2
+\lambda_A\sum_i\|A_i\|_F^2
+\lambda_C\sum_j\|C_j\|_F^2
+\lambda_D\sum_{i\ne j}\|D_{ij}\|_F^2.
\tag{9}
$$

The squared Frobenius norm sums the squared entries of each coefficient matrix. Inputs are scaled in units of five cents per liter for estimation. We penalize pair departures four times as heavily as either brand-level departure. We fit through 2022 and select the common penalty multiplier on 2023–2024. We then use all years to estimate the slopes and equilibrium dynamics at that penalty. [Appendix G](#forecast-diagnostics) describes the separate out-of-time checks.

\Needspace{5\baselineskip}

#### 4.3.2 Marginal responses and tests {#marginal-response-inference}

Write $X$ for the latest two-fuel move of each brand in the local roster. For $i\neq j$, the derivative of the fitted response to brand $j$'s move, with coefficients expressed for inputs in cents per liter, is

$$
\widehat B_{ij,m}(X)=w_{ijm}\Theta_{ij}
\begin{pmatrix}1&0\\0&1\\2d_j&0\\0&2e_j\\e_j&d_j\end{pmatrix}.
\tag{10}
$$

The first row and second column measures the additional own diesel cut from a one-cent-per-liter increase in the rival's E10 cut at $(d_j,e_j)$. For example, if the diesel equation's coefficients on $e_j$, $e_j^2$, and $d_je_j$ are $\beta_E$, $\beta_{EE}$, and $\beta_{DE}$, this derivative is $w_{ijm}(\beta_E+2\beta_{EE}e_j+\beta_{DE}d_j)$. The linear coefficient alone gives the unweighted slope at zero cuts. The derivative can vary with the size and mix of the rival's cuts.

We summarize the pooled fit by evaluating (10) at each observed action–rival history with a usable rival move and taking the mean for each of the four fuel combinations. These are changes in the conditional mean of a brand's recorded cut. They include the roster weight and hold the other rival inputs and controls fixed. At the chosen penalty the averages are linear contrasts of the fitted coefficients. We use the anchored-market-clustered covariance for these contrasts and normal interval endpoints with Bonferroni adjustment over the four reported slopes. Inference is conditional on the selected penalty.

We separately estimate a fixed three-brand system with a complete rival history, using the full quadratic for each rival in each fuel equation. We test jointly whether all cross-fuel terms vanish, and test whether each directed rival's coefficients vanish across the two fuels. The tests use episode-clustered covariance and Holm adjustment across the six directed-link tests. This design conditions on the observed markets and treats episodes within them as independent for inference.

\Needspace{5\baselineskip}

#### 4.3.3 From marginal responses to local stability {#stability-estimation}

For stability, evaluate the map with complete histories and hold the calendar controls at Wednesday noon. The own block is zero in (8). A roster with $N_m$ brands yields a $2N_m\times 2N_m$ simultaneous response Jacobian. Sequential updates use the corresponding $H$ matrices in (7).

For each market-month we require at least ten observed actions and ten usable appearances as a rival input per brand. We solve from four starts within the intersection of the observed coordinate ranges for own moves and rival inputs. Solutions must have residuals below the numerical tolerance and satisfy these range checks. The checks are coordinate by coordinate. The numerical procedure can miss roots and the range does not guarantee joint support.

We compute the simultaneous and two sequential radii at each supported root. The sequential orders follow the order of brands’ first recorded appearances and its reverse. These calculations isolate the consequences of the assumed schedule with the fitted responses held fixed. For the bilateral comparison, we keep only the two brands’ rows and columns at the full-system equilibrium, retaining the original weights. This is a local calculation holding other brands fixed. For the cross-fuel comparison, we set terms involving the other fuel to zero, solve for a new supported fixed point and recompute the radius.

We use a wild score bootstrap with one Rademacher multiplier per anchor, shared across episodes and fuels. For stability we follow the fitted root in each draw and form intervals conditional on the root remaining supported. The summaries are pointwise across markets. Correlation across anchors from common costs or centralized pricing could affect these intervals.

### 4.4 Application results {#french-fuel-results}

\Needspace{5\baselineskip}

#### 4.4.1 Same-fuel matching and cross-fuel responses {#fuel-response-results}

The pooled model uses 286,185 actions in 49,115 episodes. At least one rival move is usable for 219,421 actions, and 170,123 have complete rival histories. [Table 4](#average-marginal-responses) reports the response to a rival's latest cut, conditional on repricing and holding the other inputs fixed.

\Needspace{12\baselineskip}

[]{#average-marginal-responses}**Table 4. Average marginal responses to a rival's price cut**

| Responding fuel | Rival cuts diesel | Rival cuts E10 |
| --- | ---: | ---: |
| Diesel | 0.167 (0.0066) | 0.035 (0.0061) |
| 95 percent simultaneous interval | [0.150, 0.183] | [0.020, 0.051] |
| E10 | 0.050 (0.0043) | 0.111 (0.0087) |
| 95 percent simultaneous interval | [0.040, 0.061] | [0.089, 0.133] |

*Notes.* Entries are cents per liter of additional own cut per one-cent-per-liter increase in one rival's cut. We average the weighted derivatives in (10) over observed action–rival histories. Parentheses report anchored-market-clustered standard errors conditional on the selected penalty. The intervals adjust for the four average derivatives.

A one-cent-per-liter larger diesel cut by a rival is associated with a 0.167-cent larger own diesel cut and a 0.050-cent larger own E10 cut. The parallel E10 effects are 0.111 cents on E10 and 0.035 cents on diesel. The same-fuel responses indicate partial price matching among brands that reprice. All four average derivatives are positive after adjustment for the four comparisons. Both cross-fuel responses are economically meaningful. For example, the average diesel-to-E10 slope is about 30 percent of the diesel-to-diesel slope.

The same-fuel slopes are consistent with strategic complementarity in price setting. The cross-fuel slopes show that the adjustment extends beyond the fuel on which the rival moved. In a multiproduct best response, this can reflect a change in the marginal profit of the other fuel or interaction between the responding brand's own prices through its profit Hessian. Correlated diesel and E10 costs can also generate the same pattern. The slopes quantify the adjustment in posted cuts. The profit interpretation depends on the conditions in [Section 4.5](#interpretation).

The slopes vary with the initial rival cut because the fitted curves are quadratic. [Tables F.5–F.6](#f-pooled-tables) report the linear, square, and interaction terms for the illustrated roster. At zero rival cuts, the fitted diesel-to-diesel slope for Esso facing Total Access is 0.154 in a three-brand market after applying its one-half rival weight. The same local slope facing TotalEnergies is 0.107. These fitted values illustrate how to read a directed coefficient. Comparing the two requires an equality restriction and the covariance of the two estimates.

\Needspace{5\baselineskip}

#### 4.4.2 Joint tests in the fixed three-brand sample {#directed-response-tests}

The fixed roster of Esso, Total Access, and TotalEnergies gives a separate test of whether the cross-fuel and bilateral terms matter for the fitted response system. We estimate the quadratic curves for each directed pair on 2,598 complete-history actions across 360 episodes in six markets. Each directed pair contributes five coefficients to each of its two response equations. The cross-fuel exclusion sets the other fuel's linear and squared terms and the product of the two fuels to zero in each equation. The resulting 36 restrictions are jointly rejected ($F(36,359)=10.72$, $p<0.001$).

\Needspace{12\baselineskip}

[]{#directed-response-test-table}**Table 5. Tests of zero response by directed brand pair**

| Responding brand | Rival | $F(10,359)$ | Holm-adjusted $p$ |
| --- | --- | ---: | ---: |
| Esso | Total Access | 59.97 | $<0.001$ |
| Esso | TotalEnergies | 2.42 | $0.0085$ |
| Total Access | Esso | 6.77 | $<0.001$ |
| Total Access | TotalEnergies | 10.89 | $<0.001$ |
| TotalEnergies | Esso | 4.24 | $<0.001$ |
| TotalEnergies | Total Access | 15.27 | $<0.001$ |

*Notes.* Each test sets the ten coefficients on one rival's moves to zero across both responding fuels. The tests use episode clustering and Holm adjustment across the six directed links. The working assumption is independence across episodes within the six markets.

[Table 5](#directed-response-test-table) rejects the zero-response restriction for all six directed links at the 5 percent familywise level. This is evidence of reciprocal adjustment within the fitted three-brand system. The hypotheses concern whether a particular rival's terms contribute to the response equation. Establishing that a brand responds differently to two rivals requires testing equality of their coefficient blocks. The six-market design and its episode-level inference also limit how far the findings can be generalized. [Tables F.3–F.4](#f-pilot-tables) give the individual estimates and standard errors.

\Needspace{5\baselineskip}

#### 4.4.3 How responses propagate through the fitted system {#system-stability-results}

The baseline search finds one supported root in each of 2,577 of the 6,365 active market-months. Of the remainder, 3,232 fall below the minimum support requirement and 556 yield no root within the screened ranges. Every supported estimate is locally stable under all three update schedules. The median radius is 0.379 simultaneously and 0.152 in each sequential order, to three decimals. Conditional on supported bootstrap draws, the pointwise 95 percent intervals for the simultaneous radius have upper endpoints below one. At least 160 of 199 draws retain a supported root in 2,226 market-months.

\Needspace{12\baselineskip}

[]{#stability-comparison-table}**Table 6. Spectral radii under alternative adjustment rules**

| Specification | Market-months | Median radius |
| --- | ---: | ---: |
| Full simultaneous update | 2,577 | 0.379 |
| Sequential, first observed order | 2,577 | 0.152 |
| Sequential, reverse order | 2,577 | 0.152 |
| Full simultaneous update, three or more brands | 1,117 | 0.392 |
| Largest bilateral radius, same markets | 1,117 | 0.201 |
| Full simultaneous update, paired cross-fuel sample | 2,566 | 0.379 |
| Cross-fuel terms set to zero, fixed point recomputed | 2,566 | 0.334 |

*Notes.* The bilateral statistic is the maximum radius across brand pairs in a market-month, with other brands held fixed at the full equilibrium. We calculate differences for each pair of fitted radii before taking medians.

In the 1,460 two-brand market-months, the median simultaneous radius is 0.366 and the median sequential radius is 0.134 in either order. The sequential radius equals the square of the simultaneous radius market by market, as predicted by [Section 3.2](#equilibrium-comparative-statics). This conversion is specific to the two-brand comparison. With both fuels measured in cents per liter, the Euclidean gain $\max_{0\le k\le20}\|J_{\mathrm{round}}^k\|_2$ is one for every simultaneous fitted map. This calculation measures local amplification under simultaneous updating.

In 2,459 of the 2,577 supported market-months, the fitted simultaneous Jacobian is entrywise nonnegative. For these market-months, [Section 3.2](#equilibrium-comparative-statics) guarantees that the full radius is at least as large as the largest bilateral radius. The bound allows equality, and the inequality is strict in all 1,061 nonnegative cases with at least three brands. Of the 118 market-months with a negative entry, 62 have two brands, so the sole bilateral subsystem is the full system. In all 56 remaining market-months with a negative entry, the full radius strictly exceeds the largest bilateral radius. Across all 1,117 market-months with at least three brands, the median paired gap is 0.173.

Excluding cross-fuel terms lowers the simultaneous radius in 2,506 of the 2,566 matched market-months, with a median paired reduction of 0.045. The radius rises in the other 60, all of which have a negative entry in the full Jacobian. The restriction holds the other fitted coefficients fixed and recomputes the equilibrium. Marginal responses can change at the new equilibrium, so the principal-subsystem bound does not order these two radii. The 48-hour fit gives contraction at all 3,119 supported roots. For the 2,544 market-months supported under both episode rules, the median simultaneous radius is 0.379 at 24 hours and 0.329 at 48 hours.

In the fixed three-brand sample, the simultaneous radius drops from 0.617 to 0.467 after excluding the cross-fuel terms and solving for the restricted fixed point. The paired difference is 0.150 (95 percent episode-bootstrap interval 0.075–0.200). The interval for the full radius is 0.561–0.681, and both sequential orders also give radii below one. These estimates connect the joint exclusion test in [Section 4.4.2](#directed-response-tests) to the size of the feedback measured at equilibrium.

\begin{center}
\begin{minipage}{\linewidth}
\phantomsection\label{stability-figure}
\centering
\includegraphics[page=18,trim=34bp 157bp 36bp 144bp,clip,width=\linewidth]{research/non-conflict/france-fuel-history/French_Fuel_Empirical_Tables_and_Figures.pdf}
\begin{singlespace}
\itshape\raggedright
\textbf{Figure 2. Estimated marginal responses and cross-fuel stability.} Derived from the French fuel data. Left, average marginal responses and pointwise 95 percent market-clustered intervals. Right, distribution of simultaneous spectral radii at the paired fixed points for the full and cross-fuel exclusion models.
\end{singlespace}
\end{minipage}
\end{center}

[Figure 2](#stability-figure) shows the distribution of simultaneous radii. [Figures F.8–F.10](#f-pooled-curves) plot reciprocal slices for the illustrated three-brand market-month with the remaining coordinates held at their fitted equilibrium values. [Figure F.11](#f-system-figures) traces the estimated propagation of an Esso diesel cut through both fuels at all three brands under two move schedules.

\Needspace{5\baselineskip}

#### 4.4.4 Scalar benchmark {#scalar-fuel-benchmark}

To connect the fuel results to the original scalar framework, we estimate a pair of reciprocal curves for Intermarché and TotalEnergies separately by fuel. This is the pair with the most untied actions among two-brand markets. Following [Berman et al. (2026)](#ref-berman), the 48-hour specification includes inferred zero-change opportunities during lulls and yields 11,163 usable lagged observations. The strict quote follow-up rule yields 7,662 lagged observations without those inferred opportunities. The benchmark regresses the responding brand's cut on the previous rival cut and its square. The simple fitted reciprocal curves slope upward near the intersection. Allowing for serially and cross-correlated errors and earlier moves raises estimated persistence, particularly for E10.

\Needspace{10\baselineskip}

**Table 7. Full-round spectral radii in the two-brand benchmark**

| Specification | Diesel | E10 |
| --- | ---: | ---: |
| Simple quadratic, 48-hour episodes | 0.075 | 0.033 |
| Latest-move response with correlated errors | 0.219 | 0.244 |
| Response including earlier moves | 0.303 | 0.420 |
| Simple quadratic, strict quote follow-up | 0.115 | 0.042 |

For the simple 48-hour model, the 95 percent market-bootstrap intervals are 0.054–0.103 for diesel and 0.012–0.077 for E10. The earlier-move specification uses a lag-state Jacobian. [Tables F.1–F.2](#f-regression-tables) and [Figures F.1–F.4](#f-scalar-curves) give the underlying coefficients, standard errors, and reciprocal curves. The scalar and three-brand estimates use different samples and specifications, so their difference does not isolate the effect of adding a brand.

### 4.5 Identification and structural interpretation {#interpretation}

The estimand is the slope of the conditional mean of a posted cut at a recorded action. Its sign and magnitude describe how brands adjust when they reprice. The timing comparison in [Section 4.2.3](#episodes-and-quotes) describes how often a rival is observed to move next under a particular quote screen. A model of strategic timing would specify firms' adjustment opportunities and the information available when they decide whether to move.

The estimates can reflect common shocks. For example, a wholesale diesel cost change can lead several retailers to cut at different times, producing a positive own-on-rival slope. Joint changes in cost or demand across fuels can produce cross-fuel coefficients. Brand-by-anchor effects absorb persistent differences in baseline cuts, and calendar controls account for regular weekly and daily patterns. Recovering a causal response requires variation in one rival's prices that is independent of the responding brand's costs, demand, and unobserved incentives to reprice. A pricing authority or ownership crosswalk would also help distinguish responses between decision-makers from common pricing decisions assigned to different labels.

The two strategic hypotheses about rival identity are distinct. A firm may give different weight to particular rivals, or it may respond to the cheapest offer. The former is about equality of directed response blocks. The latter requires variation in a named rival's price conditional on the cheapest offer and starting prices. The quote data contain cases where a rival changes its price while the cheapest offer stays fixed. These observations can help distinguish the mechanisms in a design that addresses common shocks. A cheapest-price rule is smooth in a neighborhood with a unique lowest-priced rival and can have a kink where rivals tie. Stability near such a tie requires arguments that cover the relevant branches. [Appendix G](#forecast-diagnostics) reports the descriptive quote and earlier-move checks.

The system results describe the supported fixed points of the fitted latest-move law. The exercise holds the roster and background conditions fixed and compares particular schedules. If earlier moves enter the response law, stability requires the Jacobian of an enlarged state as in [Appendix D](#general-actor-results). The pointwise intervals characterize uncertainty under the maintained specifications and clustering assumptions.

A differentiated-products model could discipline the structural interpretation ([Berry, Levinsohn, and Pakes, 1995](#ref-berry)). Estimating demand would require station-by-fuel volumes, market size, and valid variation in prices, with vehicle compatibility and geography shaping the choice set. Matching demand to pricing authority under an assumed model of conduct would give markups and the profit derivatives in [Appendix E](#profit-best-responses).

## 5. Conclusion {#conclusion}

The scalar deterrence-curve model gives a direct test of whether a small disturbance grows or fades as two actors respond. The ordered product of update Jacobians extends that test to any finite number of actors and outcomes. The same construction covers alternating, sequential, simultaneous, and grouped moves. The fixed-point equations determine the levels of harm. The eigenvalues of the round derivative determine the local behavior of disturbances under a specified schedule away from the unit-circle boundary.

The extension makes it possible to trace feedback that travels through several actors or outcomes, and to distinguish a shared equilibrium from the ways different schedules approach it. In the French fuel example, cross-fuel response estimates illustrate how the additional channels can be measured and how they change persistence in a fitted system. The application estimates conditional adjustment in posted cuts. Its interpretation as causal strategic behavior depends on separating rival moves from common shocks and identifying who sets prices.

### Data and code availability {#data-and-code}

The companion replication guide (REPLICATION.md) documents the rebuild, including the pinned source snapshots and SHA-256 verification. The government archive uses the Open Licence. The station directory uses the Open Database Licence. [Government archive](https://www.prix-carburants.gouv.fr/rubrique/opendata/) · [Station directory](https://www.data.gouv.fr/datasets/referentiel-des-noms-et-enseignes-de-stations-service-enrichi-par-openstreetmap/)

\newpage

## Works Cited {#works-cited}

[]{#ref-alnowaihi}Al-Nowaihi, A., and P. L. Levine (1985). [The Stability of the Cournot Oligopoly Model: A Reassessment](https://doi.org/10.1016/0022-0531(85)90046-8). *Journal of Economic Theory* 35(2), 307–321.

[]{#ref-berman}Berman, E., P. B. Khadka, D. Klinenberg, and E. F. Klor (2026). [Deterrence Through Response Curves: An Empirical Analysis of the Gaza-Israel Conflict](https://www.nber.org/papers/w33273). July 2026 version of NBER Working Paper No. 33273. The NBER record lists the original December 2024 issue date.

[]{#ref-berry}Berry, S., J. Levinsohn, and A. Pakes (1995). [Automobile Prices in Market Equilibrium](https://doi.org/10.2307/2171802). *Econometrica* 63(4), 841–890.

[]{#ref-borenstein}Borenstein, S., A. C. Cameron, and R. Gilbert (1997). [Do Gasoline Prices Respond Asymmetrically to Crude Oil Price Changes?](https://doi.org/10.1162/003355397555118) *Quarterly Journal of Economics* 112(1), 305–339.

[]{#ref-dixit}Dixit, A. (1986). [Comparative Statics for Oligopoly](https://doi.org/10.2307/2526609). *International Economic Review* 27(1), 107–122.

[]{#ref-fisher}Fisher, F. M. (1961). [The Stability of the Cournot Oligopoly Solution: The Effects of Speeds of Adjustment and Increasing Marginal Costs](https://doi.org/10.2307/2295710). *Review of Economic Studies* 28(2), 125–135.

[]{#ref-gale}Gale, D., and H. Nikaidô (1965). [The Jacobian matrix and global univalence of mappings](https://doi.org/10.1007/BF01360282). *Mathematische Annalen*, 159, 81–93.

[]{#ref-hahn}Hahn, F. H. (1962). [The Stability of the Cournot Oligopoly Solution](https://doi.org/10.2307/2296310). *Review of Economic Studies* 29(4), 329–331.

[]{#ref-horn}Horn, R. A., and C. R. Johnson (2013). [*Matrix Analysis*](https://doi.org/10.1017/CBO9781139020411), 2nd ed. Cambridge University Press.

[]{#ref-kuznetsov}Kuznetsov, Y. A. (2004). [*Elements of Applied Bifurcation Theory*](https://link.springer.com/book/10.1007/978-1-4757-3978-7), 3rd ed. Springer.

[]{#ref-lewis}Lewis, M. S. (2012). [Price Leadership and Coordination in Retail Gasoline Markets with Price Cycles](https://www.sciencedirect.com/science/article/abs/pii/S0167718711001081). *International Journal of Industrial Organization* 30(4), 342–351.

[]{#ref-maskin}Maskin, E., and J. Tirole (1988). [A Theory of Dynamic Oligopoly, II: Price Competition, Kinked Demand Curves, and Edgeworth Cycles](https://doi.org/10.2307/1911701). *Econometrica* 56(3), 571–599.

[]{#ref-mas-colell}Mas-Colell, A., M. D. Whinston, and J. R. Green (1995). [*Microeconomic Theory*](https://ideas.repec.org/b/oxp/obooks/9780195102680.html). Oxford University Press.

[]{#ref-noel}Noel, M. D. (2007). [Edgeworth Price Cycles, Cost-Based Pricing, and Sticky Pricing in Retail Gasoline Markets](https://doi.org/10.1162/rest.89.2.324). *Review of Economics and Statistics* 89(2), 324–334.

[]{#ref-rudin}Rudin, W. (1976). [*Principles of Mathematical Analysis*](https://libcat.kyu.ac.ug/cgi-bin/koha/opac-ISBDdetail.pl?biblionumber=12988), 3rd ed. McGraw-Hill.

[]{#ref-samuelson}Samuelson, P. A. (1947). [*Foundations of Economic Analysis*](https://library.cbn.gov.ng/cgi-bin/koha/opac-MARCdetail.pl?biblionumber=6156). Harvard University Press.

[]{#ref-stein}Stein, P., and R. L. Rosenberg (1948). [On the Solution of Linear Simultaneous Equations by Iteration](https://doi.org/10.1112/jlms/s1-23.2.111). *Journal of the London Mathematical Society* 23(2), 111–118.

[]{#ref-teschl}Teschl, G. (2012). [*Ordinary Differential Equations and Dynamical Systems*](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/index.html). Graduate Studies in Mathematics 140. American Mathematical Society.

[]{#ref-theocharis}Theocharis, R. D. (1960). [On the Stability of the Cournot Solution on the Oligopoly Problem](https://doi.org/10.2307/2296135). *Review of Economic Studies* 27(2), 133–134.

[]{#ref-trefethen}Trefethen, L. N. (1997). [Pseudospectra of Linear Operators](https://doi.org/10.1137/S0036144595295284). *SIAM Review* 39(3), 383–406.

[]{#ref-varga}Varga, R. S. (2000). [*Matrix Iterative Analysis*](https://doi.org/10.1007/978-3-642-05156-2), 2nd ed. Springer.

\newpage

## Appendix A. Formal results for two alternating actors {#two-actor-theorems}


Let $K^A,K^B\subseteq\mathbb{R}_+^n$ be the feasible damage spaces. Set $x=D^A$ and define $F(x)=R^B(R^A(x))$, the damage to A after one round in which A moves first and B responds. By (3), an equilibrium corresponds to a fixed point $F(x^*)=x^*$ with $D^{B*}=R^A(x^*)$. Write $G(x)=x-F(x)$ and $M(x)=DF(x)=J^B(R^A(x))J^A(x)$. Proofs are in [Appendix B](#two-actor-proofs).

**Theorem 1 (Existence).** If both damage spaces are nonempty, compact and convex, the responses are continuous, and $R^A(K^A)\subseteq K^B,\ R^B(K^B)\subseteq K^A$, a deterrence equilibrium exists.

**Theorem 2 (Local uniqueness).** At an interior equilibrium with continuously differentiable responses in a neighborhood, the equilibrium is locally unique if

$$
\det(I_n-M(x^*))\ne0.\tag{A.1}
$$

Thus an equilibrium is isolated if $+1$ is absent from the spectrum, a condition compatible with expanding modes.

**Theorem 3 (Global uniqueness).** On a rectangular feasible domain, suppose F is continuously differentiable on an open neighborhood and $I_n-M(x)$ is a P-matrix throughout the domain. Then there is at most one equilibrium.

The P-matrix condition means every principal minor is positive ([Gale and Nikaidô, 1965](#ref-gale)). A rectangular domain is a sufficient-condition assumption specific to this test. On a nonrectangular feasible set the same test works if $G$ extends differentiably to a containing rectangle with a P-matrix derivative throughout. Otherwise, global uniqueness requires a separate argument.

$$
\det[(I_n-M(x))_{SS}]>0,\qquad\varnothing\ne S\subseteq\{1,\ldots,n\}.\tag{A.2}
$$

**Theorem 4 (Local stability).** Suppose $F$ is continuously differentiable near an interior equilibrium. With $M^*=M(x^*)$, the equilibrium is locally asymptotically stable if $\rho(M^*)<1$ and unstable if $\rho(M^*)>1$. At $\rho(M^*)=1$, higher-order terms can determine stability, as in [Section 3.1](#local-stability).

Let $\lambda_1,\ldots,\lambda_n$ be the eigenvalues of $M^*$, counted with algebraic multiplicity. The reduced state's counts of contracting, expanding, and critical eigenvalues are

$$
\begin{aligned}n_s&=\#\{i:|\lambda_i|<1\},\\ n_u&=\#\{i:|\lambda_i|>1\},\\ n_c&=\#\{i:|\lambda_i|=1\},\qquad n_s+n_u+n_c=n.\end{aligned}\tag{A.3}
$$

These count dimensions of real generalized eigenspaces, including both members of complex conjugate pairs ([Kuznetsov, 2004](#ref-kuznetsov)).

Negative real eigenvalues give alternating deviations along their modes. Complex eigenvalues give rotation in real invariant subspaces.

**Theorem 5 (Global convergence).** Suppose $K^A$ is nonempty, closed, convex and invariant under F, which is continuously differentiable on a neighborhood. If for a common induced matrix norm

$$
\sup_{x\in K^A}\|M(x)\|\le c<1,\tag{A.4}
$$

then the equilibrium is unique on $K^A$, its basin is all of $K^A$, and $\|F^k(x_0)-x^*\|\le c^k\|x_0-x^*\|$ after $k$ rounds. For the infinity norm, apply the bound to maximum absolute row sums. Global convergence here requires the uniform bound in a common norm.

**Theorem 6 (Stable and unstable manifolds).** At a hyperbolic interior equilibrium of a continuously differentiable map, the local stable manifold has dimension $n_s$ and is tangent to the stable generalized eigenspace. The local unstable manifold has dimension $n_u$ and is tangent to the unstable generalized eigenspace. For a singular map, membership in the unstable manifold means that the point admits a local backward orbit converging to the equilibrium.

The basin of attraction is

$$
\mathcal B(x^*)=\{x_0\in K^A:\lim_{k\to\infty}F^k(x_0)=x^*\}.\tag{A.5}
$$

When $n_u=1$, the stable manifold has codimension one and may form part of a basin boundary. Trajectories leaving a neighborhood can approach another equilibrium or invariant set.

**Proposition 1 (Cross-dimensional responses).** For $n\ge2$, the isolated-dimension conditions $|J_{ii}^A J_{ii}^B|<1$ for every i are neither necessary nor sufficient for $\rho(J^B J^A)<1$.

[Appendix B](#two-actor-proofs) gives examples in both directions. When both response Jacobians are nonnegative, each isolated product is bounded above by the corresponding diagonal entry of $M$ and hence by $\rho(M)$. The isolated conditions are therefore necessary in the nonnegative case. The counterexample to necessity uses signed marginal responses.

**Proposition 2 (Equilibrium sensitivity).** If $F(x;\theta)$ is jointly continuously differentiable near a regular interior equilibrium satisfying (A.1), a locally unique differentiable equilibrium branch exists and obeys

$$
\frac{\partial x^*}{\partial\theta}=(I_n-M^*)^{-1}\frac{\partial F(x^*;\theta)}{\partial\theta}.\tag{A.6}
$$

An eigenvalue approaching $+1$ may amplify parameter changes that load on its mode.

**Quadratic responses.** For actor $j$ and output dimension $i$, a general second-order specification is

$$
R_i^j(z)=\alpha_i^j+(\beta_i^j)^\top z+z^\top Q_i^jz,\qquad Q_i^j=(Q_i^j)^\top.\tag{A.7}
$$

Its gradient is $\beta_i^j+2Q_i^jz$. Signs are unrestricted subject to nonnegative predicted damage on the feasible domain. Flooring the response at zero can introduce kinks.

### A.1 A quadratic example

For an illustration, take identical actors with human and physical damage measured in normalized units $(x,y)$. Each actor inflicts damage according to

$$
R_1(x,y)=0.1+0.6x+0.2y-0.1x^2-0.05xy,\tag{A.8}
$$

$$
R_2(x,y)=0.1+0.2x+0.6y-0.1y^2-0.05xy.\tag{A.9}
$$

On $K=[0,2]^2$, either type of damage reduces the marginal response to the other through the negative interaction term. The same-dimension quadratic terms give diminishing marginal responses.

Consider a symmetric candidate with all four damage levels equal to $d$. It satisfies

$$
d=0.1+0.8d-0.15d^2,\qquad d^*=\frac{-0.2+\sqrt{0.1}}{0.3}\approx0.3874.\tag{A.10}
$$

The positive root lies in $K$. The Jacobian of either actor is

$$
J(x,y)=\begin{pmatrix}0.6-0.2x-0.05y&0.2-0.05x\\0.2-0.05y&0.6-0.2y-0.05x\end{pmatrix}.\tag{A.11}
$$

At the symmetric equilibrium, the composite Jacobian is $M^*=J(d^*,d^*)^2$.

**Stability.** The eigenvectors $(1,1)^\prime$ and $(1,-1)^\prime$ represent changes in aggregate normalized damage and in the composition of damage, respectively. The associated composite eigenvalues are

$$
\lambda_+=(0.8-0.3d^*)^2\approx0.4675,\qquad\lambda_-=(0.4-0.2d^*)^2\approx0.1040.\tag{A.12}
$$

Both modes contract. A perturbation that raises human and physical damage together dissipates more slowly than one that redistributes damage between them.

**Uniqueness on the feasible damage space.** On $K=[0,2]^2$, all four marginal responses are positive. The minimum response is 0.1 and the maximum is $R_1(2,2)=R_2(2,2)=1.1$. Hence K is invariant under either response function. The maximum absolute row sum of the Jacobian is attained at the origin, giving

$$
\sup_{z\in K}\|J(z)\|_\infty=0.8,\qquad\sup_{z\in K}\|M(z)\|_\infty\le0.64<1.\tag{A.13}
$$

Theorem 5 gives uniqueness, including asymmetric candidates, and global convergence on $K$.

## Appendix B. Proofs of theorems and propositions {#two-actor-proofs}

[Appendix A](#two-actor-theorems) states the theorems and propositions proved below.


**Proof of Theorem 1.** The two inclusions make $F$ a continuous self-map of $K^A$. Brouwer's theorem ([Mas-Colell, Whinston, and Green, 1995](#ref-mas-colell)) supplies a fixed point $x^*$. Pair it with $R^A(x^*)\in K^B$ to obtain an equilibrium. Conversely, any equilibrium gives a fixed point of $F$. $\square$

**Proof of Theorem 2.** The chain rule gives $DG(x^*)=I_n-M(x^*)$. By (A.1), the inverse function theorem gives a neighborhood in which $G$ is one-to-one. Its zero there gives the locally unique equilibrium pair. $\square$

**Proof of Theorem 3.** The Gale–Nikaidô theorem states that a continuously differentiable map with a P-matrix Jacobian throughout a rectangle is injective there. Apply it to $G$, whose Jacobian is $I_n-M(x)$. Two distinct equilibria would give two distinct zeros of $G$, contradicting injectivity. For unbounded rectangles, any two candidate points lie in a bounded subrectangle, to which the same argument applies. $\square$

**Proof of Theorem 4.** Translate the fixed point to the origin, so the map is $h\mapsto M^*h+r(h)$, with $\|r(h)\|/\|h\|\to0$. If $\rho(M^*)<1$, there is a vector norm whose induced matrix norm satisfies $\|M^*\|<a<1$ ([Horn and Johnson, 2013](#ref-horn)). For sufficiently small $h$, $\|r(h)\|\le(1-a)\|h\|/2$. Hence the translated map contracts distance to zero by a factor at most $(1+a)/2<1$. Iteration proves local asymptotic stability.

If $\rho(M^*)>1$, split into real invariant spaces for moduli at most one and moduli greater than one. Write their coordinates as $(s,u)$ and the corresponding linear blocks as $A$ and $C$. Choose $1<a<b$ with $b$ below the smallest expanding modulus. In adapted norms $\|A\|\le a$ and $\|C^{-1}\|\le b^{-1}$. Use the maximum norm across the two blocks. On a sufficiently small ball the nonlinear remainder is bounded by $\epsilon\|(s,u)\|$, with $b-\epsilon>\max\{1,a+\epsilon\}$. In the cone $\|s\|\le\|u\|$ the next iterate satisfies

$$
\|u^+\|\ge(b-\epsilon)\|u\|,\qquad
\|s^+\|\le(a+\epsilon)\|u\|.
$$

The cone is invariant while the orbit stays in the ball, and every nonzero point in it eventually leaves. Such points exist arbitrarily near the equilibrium, proving Lyapunov instability. When every eigenvalue is expanding, the argument uses the entire state as $u$ and proves repulsion. With a mixed hyperbolic spectrum, Theorem 6 gives the stable and unstable manifolds.

The critical examples in [Section 3.1](#local-stability) show how maps with the same unit eigenvalue can differ in local stability. $\square$

**Proof of Theorem 5.** Convexity ensures that the segment between any $x,z\in K^A$ lies in $K^A$. By the fundamental theorem of calculus,

$$
F(x)-F(z)=\int_0^1M(z+t(x-z))(x-z)\,dt.
$$

Taking the induced norm gives $\|F(x)-F(z)\|\le c\|x-z\|$. Since $F$ maps the closed set $K^A$ into itself, Banach's theorem ([Rudin, 1976](#ref-rudin)) gives the fixed point and its basin. Iterating the inequality with $z=x^*$ gives the convergence bound. $\square$

**Proof of Theorem 6.** Translate the fixed point to the origin and write the map on the hyperbolic splitting as $(s,u)\mapsto(As,Cu)+g(s,u)$, where $g(0)=0$, $Dg(0)=0$, and adapted norms give $\|A\|,\|C^{-1}\|<1$. Multiply $g$ by a smooth cutoff equal to one in a small ball and zero outside a larger ball of twice the radius. Shrinking the radius makes the Lipschitz constant arbitrarily small. Both the cutoff term in the derivative and $Dg$ tend uniformly to zero there. We use the orbit-sequence construction ([Teschl, 2012, Section 10.4](#ref-teschl)) and give the details for a possibly singular $A$.

For fixed $s_0=\xi$, a bounded forward orbit $z_k=(s_k,u_k)$ must satisfy, for $k\ge0$,

$$
\begin{aligned}
s_k &= A^k\xi+\sum_{j=0}^{k-1} A^{k-1-j}g_s(z_j),\\
u_k &=-\sum_{j=k}^{\infty} C^{k-1-j}g_u(z_j).
\end{aligned}
$$

The first identity follows by forward iteration and the second by backward summation of the expanding equation, with the terminal term tending to zero by boundedness. Conversely these identities imply the original recurrence. In the supremum norm on sequences, the right side is a contraction for a sufficiently small Lipschitz constant, by the geometric-series bounds on $A$ and $C^{-1}$. It maps sequences tending to zero into themselves, so the unique bounded solution converges to zero. A sufficiently small $\xi$ gives a solution entirely inside the ball where the cutoff is one. The solution depends continuously differentiably on $\xi$ by the implicit function theorem on bounded sequences, since the derivative of the contraction has norm below one. At $\xi=0$ the linearized solution is $(A^k\xi,0)$, so the graph $\xi\mapsto u_0$ is tangent to $E^s$.

For fixed $u_0=\eta$, a bounded backward orbit for $k\le0$ solves

$$
\begin{aligned}
s_k &= \sum_{j=-\infty}^{k-1} A^{k-1-j}g_s(z_j),\\
u_k &= C^k\eta-\sum_{j=k}^{-1} C^{k-1-j}g_u(z_j).
\end{aligned}
$$

The same contraction argument gives a unique backward history in the local construction, tending to zero as $k\to-\infty$, and a continuously differentiable graph $\eta\mapsto s_0$ tangent to $E^u$. These graphs have the asserted dimensions and are locally invariant by shifting their orbit sequences. The construction uses only nonnegative powers of $A$ and inverse powers of $C$. If $n_u=1$, the local stable manifold has codimension one, which alone gives no global basin-boundary result. $\square$

**Proof of Proposition 1.** For $n=2$, take identical Jacobians $J^A=J^B=C$ with

$$
C=\begin{pmatrix}.4&.8\\.8&.4\end{pmatrix}.
$$

Both isolated coefficients are $.16<1$, but $C$ has eigenvalues $1.2,-.4$, so $C^2$ has eigenvalues $1.44,.16$. This disproves sufficiency. For necessity, take instead

$$
C=\begin{pmatrix}1.2&1.2\\-1.2&-1.1\end{pmatrix}.
$$

The isolated coefficients are $1.44,1.21>1$. The trace and determinant of $C$ are $.1,.12$; its discriminant is negative. Both eigenvalues have modulus $\sqrt{.12}$, so both eigenvalues of $C^2$ have modulus $.12<1$. For any $n>2$, append the block $.5I_{n-2}$ to each actor’s Jacobian; the extra composite eigenvalues are $.25$, leaving both counterexamples intact. These derivatives are feasible locally: choose a strictly positive equilibrium vector and affine responses with these derivatives in a sufficiently small neighborhood. If globally nonnegative responses are required, a smooth cutoff to the positive constant equilibrium vector outside that neighborhood preserves the derivatives. $\square$

**Proof of Proposition 2.** By (A.1), the implicit function theorem ([Rudin, 1976](#ref-rudin)) gives a locally unique differentiable branch of zeros of $G(x,\theta)=x-F(x;\theta)$. Differentiating $G(x^*(\theta),\theta)=0$ yields (A.6). The other actor's comparative statics follow by differentiating $R^A(x^*(\theta);\theta)$. $\square$

## Appendix C. The two-dimensional case {#two-dimensional-case}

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

For comparative statics, the inverse appearing in [Appendix A](#two-actor-theorems) is

$$
(I_2-M^*)^{-1}=\frac{1}{1-T+\Delta}\begin{pmatrix}1-m_{22}&m_{12}\\m_{21}&1-m_{11}\end{pmatrix},\tag{C.6}
$$

where the entries, trace and determinant are evaluated at equilibrium.

Define $p=1-T+\Delta$ and $q=1+T+\Delta$.

\Needspace{9\baselineskip}

**Table C1. Two-dimensional equilibrium types**

| Type | Trace–determinant criterion |
|---|---|
| Fully stable | Jury inequalities (C.5) |
| Saddle | $pq<0$ |
| Repeller | $\lvert\Delta\rvert>1$, $\Delta p>0$, $\Delta q>0$ |
| Critical | $(p=0\text{ or }q=0)$ with $\lvert\Delta\rvert\le1$, or $\Delta=1$ with $\lvert T\rvert<2$ |
| Critical and unstable | $(p=0\text{ or }q=0)$ with $\lvert\Delta\rvert>1$ |

The saddle criterion follows from $pq=(1-\lambda_1^2)(1-\lambda_2^2)$. The repeller criterion follows by applying the Jury inequalities to the inverse matrix, whose trace and determinant are $T/\Delta$ and $1/\Delta$. When $p=0$ or $q=0$, one root is $+1$ or $-1$ and the other has modulus $|\Delta|$. This distinguishes the last two rows.

Complex eigenvalues arise when $T^2<4\Delta$ and have modulus $\sqrt{\Delta}$. The boundaries $p=0$, $q=0$, and $\Delta=1$ with $|T|<2$ correspond respectively to eigenvalues $+1$, $-1$, and a complex unit-modulus pair.

## Appendix D. Results for $N$ actors {#general-actor-results}

**Common equilibrium set.** A joint response fixed point is fixed by every group update. Conversely, if $X^{(q)}=X^{(0)}$, the block for each actor $i\in S_r$ equals $x_i^{(0)}$ both before and after its only update. Before the update it has yet to change. Afterward it equals $x_i^{(q)}$. Thus every intermediate state is $X^{(0)}$, and each response reproduces its starting block. At a joint equilibrium the factors in (7) are therefore all evaluated at $X^*$.

**Responses with memory.** Augment the state with finite registers of past moves or states. Suppose the registers only append actual stage or round snapshots and discard the oldest entries, and each register advances at least once per round. Also suppose each actor’s response on a constant history at given background conditions is the same at any phase or under any schedule. A fixed augmented round then has constant histories. Each move block changes at most once, so a round that returns to its initial state leaves every move block unchanged at every stage. Repeating the fixed round eventually replaces every old register entry with the same unchanged values. Conversely, any fixed point of the response evaluated on a constant history is fixed by every such schedule when paired with that history. This argument covers shifts within as well as between rounds. If recorded histories include a phase-dependent input, the constant-history condition needs to be checked for that input.

The stability derivative includes the history-shift rows. For stage maps $V_1,\ldots,V_q$ on an augmented state $Z$, it is $DV_q(Z^{(q-1)})\cdots DV_1(Z^{(0)})$, evaluated along the fixed round. In general the results below for a memoryless round do not characterize dynamics with history registers.

### D.1 Examples under different move schedules {#schedule-examples}

**A three-actor feedback loop.** Suppose each actor has one outcome. Near equilibrium A responds to C with slope $a$, B to A with slope $b$, and C to B with slope $c$. All other slopes are zero. Under simultaneous updating, the characteristic polynomial is $\lambda^3-abc$, so the spectral radius is $|abc|^{1/3}$. Under the sequential order A, B, C, an initial deviation in C returns to C as $abc$ times that deviation after one round. The two other eigenvalues of the full-round derivative are zero because the round ignores the old A and B moves. If $a=b=c=1.1$, the simultaneous spectral radius is $1.1$ and the sequential spectral radius is $1.331$. The sequential round traverses three links of this single loop and a simultaneous round traverses one. The growth factor per link is $1.331^{1/3}=1.1$ in both cases.

Now add a reverse link of slope $0.2$ to every pair. Each pair in isolation contracts, with simultaneous radius $\sqrt{0.22}$ and sequential radius $0.22$. The full simultaneous matrix is nonnegative with every row summing to $1.3$, so its spectral radius is $1.3$. The full system is also unstable under every sequential or grouped schedule by the nonnegativity result in [Section 3.2](#equilibrium-comparative-statics).

**A change in stability.** Stack the players’ deviations as $(x_A,x_B,x_C)$. Each player's response is $-0.6$ times the sum of its two rivals' deviations. The simultaneous update $H_{\{A,B,C\}}$ has zero diagonal entries and every off-diagonal entry is $-0.6$. Its eigenvalues are $-1.2,0.6,0.6$. A common deviation therefore changes sign each round and grows in magnitude. For the sequential order A, B, C, the derivative from (7) is
$$
J_{\rm round}=H_{\{C\}}H_{\{B\}}H_{\{A\}}=\begin{pmatrix}
0&-0.6&-0.6\\
0&0.36&-0.24\\
0&0.144&0.504
\end{pmatrix}.
$$
Its characteristic polynomial is $\lambda(\lambda^2-0.864\lambda+0.216)$. The two nonzero eigenvalues are complex conjugates of modulus $\sqrt{0.216}\approx0.465$. Thus the common fixed point is stable with sequential updates and unstable with simultaneous updates.

### D.2 Equilibrium properties and schedule comparisons {#schedule-comparisons}

If the continuous joint response maps a nonempty compact convex product into itself, Brouwer gives an equilibrium for every schedule. For a continuously differentiable round map, the uniqueness, local stability, and convergence proofs in [Appendix B](#two-actor-proofs) apply with $\Phi$ in place of $F$ and $D\Phi$ in place of $M$. In particular, a P-matrix derivative of $X-\Phi(X)$ on a rectangular domain gives global uniqueness. A uniform contraction bound in a common norm on a closed convex invariant set gives convergence from every point in that set. The basin defined using $\Phi$ can depend on the move schedule.

For a regular equilibrium branch, differentiating $X^*=\Phi(X^*;\theta)$ gives

$$
\frac{\partial X^*}{\partial\theta}
=(I_m-D_X\Phi(X^*;\theta))^{-1}D_\theta\Phi(X^*;\theta).
\tag{D.1}
$$

Evaluated at a common equilibrium, the direct parameter perturbation enters each updated group just as a perturbation to its response intercept would. Write $C=D_\theta\mathcal R(X^*;\theta)$. With the initial state held fixed, the final response to $\Delta\theta$ satisfies $\Delta X^+=L\Delta X^++C\Delta\theta$, so $D_\theta\Phi=(I_m-L)^{-1}C$. Substituting this into (D.1) and factoring $I_m-D_X\Phi$ as in [Section 3.2](#equilibrium-comparative-statics) gives $(I_m-B)^{-1}C$ for every schedule.

**Two operators with the same threshold.** With two actors, no own-state dependence, and the damage coordinates of [Section 2.3](#two-actor-vector), the simultaneous derivative is $\bigl(\begin{smallmatrix}0&J^B\\J^A&0\end{smallmatrix}\bigr)$. Its characteristic polynomial is $\det(\lambda^2 I_n-J^BJ^A)$, obtained by block elimination for $\lambda\ne0$ and extended to zero by polynomial identity. The eigenvalues are the signed square roots of the eigenvalues of $J^BJ^A$, counted with multiplicities. Equation (5) gives the sequential radius, which is the simultaneous radius squared. Reversing the order replaces $J^BJ^A$ by $J^AJ^B$. These products have the same characteristic polynomial by the determinant identity $\det(I-AB)=\det(I-BA)$. With unequal block dimensions the nonzero spectrum still agrees.

**Proof of the nonnegative schedule bounds.** Use the splitting $B=L+U$ from [Section 3.2](#equilibrium-comparative-statics), and put $T=(I_m-L)^{-1}U$. When $B\ge0$ entrywise, $L,U,T$ are nonnegative. In particular, $(I_m-L)^{-1}=I_m+L+\cdots+L^{q-1}\ge0$. For $t>0$ set $Q_t=L+U/t$. For a nonnegative matrix $Q$, $\rho(Q)<1$ is equivalent to the existence of $v>0$ such that $Qv<v$ entrywise. One direction follows by the weighted maximum norm and the other by taking $v=(I-Q)^{-1}\mathbf1$.

If $\rho(Q_t)<1$, take $v>0$ with $Q_t v<v$. Apply $(I_m-L)^{-1}$ to obtain $Tv/t<v$. If $\rho(T)<t$, the vector $v=(I_m-T/t)^{-1}(I_m-L)^{-1}\mathbf1$ is positive and satisfies $(I_m-Q_t)v=\mathbf1$. Thus $\rho(Q_t)<1$ if and only if $\rho(T)<t$. The corresponding equality and greater-than comparisons follow by continuity and the following bound. For $t_2>t_1>0$, every nonzero term of $(Q_{t_2})^q$ contains at least one $U/t_2$, because $L^q=0$. Thus $(Q_{t_2})^q\le(t_1/t_2)(Q_{t_1})^q$ entrywise, which makes $\rho(Q_t)$ strictly decreasing wherever it is positive.

For $r=\rho(B)>0$, the matrix $rQ_r=rL+U$ is entrywise at most $B$ when $r<1$, identical when $r=1$, and at least $B$ when $r>1$. Perron–Frobenius monotonicity ([Horn and Johnson, 2013](#ref-horn)) and the comparison just proved give the stated bounds, with strict inequalities for irreducible $B$ and $L\ne0$ when $r\ne1$. If $r=0$, $B$ has an acyclic directed graph. Each entry of $T$ represents a path in that graph, so $T$ is also acyclic and has radius zero. Equality away from zero and one can occur. For example, let only A and B respond to one another with slopes of $1/2$, add an independent C, and update $\{A,B\}$ then $\{C\}$. Here $L=0$ and both radii are $1/2$.

Padding a nonnegative principal submatrix of $B$ with zero rows and columns yields a matrix bounded above by $B$ entrywise. Its spectral radius is therefore at most the full simultaneous radius. For a pair of actors, this compares the subsystem holding all other coordinates fixed at the common equilibrium. It explains why bilateral contraction alone is insufficient, and why an expanding bilateral mode rules out full simultaneous contraction in the nonnegative case. $\square$

### D.3 Redundant coordinates and boundary equilibria {#state-and-boundaries}

**Structural zeros and exact reduction.** After permuting the moving coordinates first, the group derivative is

$$
H_S=\begin{pmatrix}B_{SS}&B_{S,S^c}\\0&I\end{pmatrix}.
$$

The round derivative is singular exactly when at least one such $B_{SS}$ is singular. For a singleton with no own-state dependence, the group update ignores its actor’s entire incoming block. A group with simultaneous interactions or own-state dependence can have an invertible $B_{SS}$.

An exact state reduction is available when the round depends only on retained coordinates. For example, if the first group ignores a subset of its own incoming coordinates in a neighborhood, the entire round ignores them. Let $P$ project onto the retained coordinates and factor $\Phi=\Psi P$. The reduced round is $P\Psi$. The full and reduced derivatives are $D\Psi\,P$ and $P\,D\Psi$ at the respective fixed points. By the rectangular determinant identity, they have the same spectrum apart from the extra zeros in the full state. The discarded input is erased after the first round, and subsequent full states are recovered by applying $\Psi$ to the previous reduced state. If a later group has the same overwrite property, the round can be sampled immediately before that group. At a common fixed point the cyclic permutations of the Jacobian product have the same spectrum. A singular derivative alone does not imply that a coordinate can be dropped from the nonlinear state. Use the full state when such a reduction is unavailable.

**Strictly binding zero floors.** Suppose each constrained component is updated as $\max\{0,\widetilde R_{i\ell}(X)\}$ with continuously differentiable raw response $\widetilde R_{i\ell}$. At a fixed point, suppose $\widetilde R_{i\ell}(X^*)<0$ for every constrained coordinate whose value is zero. Every intermediate stage leaves $X^*$ fixed. By continuity and the finite number of stages there is a common neighborhood where each of those coordinates is reset to zero at its update, and every positive constrained coordinate uses its smooth raw response. A full round maps this neighborhood into the face with the binding coordinates zero. On that face the free coordinates of the round map are continuously differentiable near the fixed point. Because the first round brings nearby feasible initial states into the face continuously, a free-coordinate radius below one gives local asymptotic stability in the feasible state space. A radius above one gives instability along feasible perturbations in the face. With no free coordinates the entire nearby feasible state returns in one round. A binding coordinate with raw response equal to zero fails the strict condition and can require a one-sided analysis.

\newpage

## Appendix E. Response curves from profit maximization {#profit-best-responses}

### E.1 Best responses from a general profit function

When firm $i$ updates, it chooses its price vector $p_i$ to maximize current profit $\pi_i(p_i,p_{-i};z)$, taking rivals' prices $p_{-i}$ and background conditions $z$ as given. In the fuel application $p_i=(p_{iD},p_{iE})^\top$ is the vector of diesel and E10 prices in cents per liter. The argument applies to any fixed roster and any number of products per firm. Suppose profit is three times continuously differentiable. At an interior optimal price vector $p_i=b_i(p_{-i};z)$, the first-order conditions are

$$
F_i(b_i(p_{-i};z),p_{-i};z)=0,
\qquad F_i(p_i,p_{-i};z)=\nabla_{p_i}\pi_i(p_i,p_{-i};z).
\tag{E.1}
$$

Let $K_i=D_{p_i}F_i$ be the Hessian of profit with respect to the firm's own prices, evaluated at the optimum. If $K_i$ is negative definite, the optimum is a strict local maximum. The implicit function theorem gives a locally unique, twice continuously differentiable branch of best responses through that optimum. Write $C_{ij}=D_{p_j}F_i$ for how rival $j$'s prices change $i$'s marginal profits. Differentiating (E.1) with respect to $p_j$ gives

$$
K_i\frac{\partial b_i}{\partial p_j}+C_{ij}=0,
\qquad
\frac{\partial b_i}{\partial p_j}=-K_i^{-1}C_{ij}.
\tag{E.2}
$$

For diesel and E10, (E.2) is a $2\times 2$ block. Its first row and second column gives the response of $i$'s diesel price to $j$'s E10 price. That slope combines the effect of the rival's price on marginal profit with the way the firm's own two prices interact in its profit function.

### E.2 Signed cuts and the first-order approximation

Fix reference prices $\bar p=(\bar p_1,\ldots,\bar p_N)$ and keep costs and demand conditions fixed. If rival $j$ cuts its prices by $x_j$, the new prices are $p_j=\bar p_j-x_j$. The profit-maximizing signed cut by $i$, measured from its own reference prices, is

$$
R_i(x_{-i};\bar p,z)=\bar p_i-b_i(\bar p_{-i}-x_{-i};z).
\tag{E.3}
$$

A larger rival cut lowers the rival price, and a larger own cut lowers the own price. The two sign changes cancel in the first derivative. Thus $D_{x_j}R_i=-K_i^{-1}C_{ij}$ at the optimum associated with the given rival prices. The first-order approximation near zero rival cuts is $R_i(0)+D R_i(0)x_{-i}$. The intercept is the optimal own cut when rivals stay at their reference prices. It is zero when the reference prices form a price equilibrium.

The fixed change of coordinates preserves the update Jacobians. At the cut equilibrium $X^*=\bar p-p^*$, the first-order blocks therefore give the full-round derivative (7). For two single-product firms moving in turn, this reduces to the slope product in [Section 2.1](#scalar-response).

### E.3 Second-order responses and interactions across rivals

The second-order approximation lets the slope change with the size and mix of the rivals' cuts. Holding $\bar p$ and $z$ fixed, expand around zero rival cuts to get

$$
R_i(x_{-i})=R_i(0)+D R_i(0)x_{-i}
+\tfrac12 D^2 R_i(0)[x_{-i},x_{-i}]+o(\|x_{-i}\|^2).
\tag{E.4}
$$

Let $u$ and $v$ be two directions in rival prices, and let $T_i u=(D b_i\,u,u)$ denote the associated change in all prices along $i$'s best response. Differentiating (E.1) twice gives $K_i D^2 b_i[u,v]+D^2 F_i[T_i u,T_i v]=0$, where $D^2 F_i$ differentiates over all prices. At $p_{-i}=\bar p_{-i}$ and $p_i=b_i(\bar p_{-i};z)$, this implies

$$
D^2 R_i(0)[u,v]=K_i^{-1}D^2 F_i[T_i u,T_i v].
\tag{E.5}
$$

The two input sign changes cancel in the second derivative. The output sign in (E.3) gives $D^2 R_i=-D^2 b_i$. Within a rival's block, the second derivative gives the squares of its diesel and E10 cuts and the product of those cuts. Blocks that involve two different rivals give additional terms, such as the product of B's diesel cut and C's E10 cut. Equation (8) keeps interactions within each rival and adds the contributions across rivals. In markets with enough variation in joint moves, we can test that restriction by adding the cross-rival products and scoring both fits on the same held-out actions.

### E.4 Price levels and rolling cuts {#price-levels-and-cuts}

The structural dynamics operate in price levels. At each group update, moving firms replace $p_i$ by $b_i(p_{-i};z)$ and other firms retain their prices. Denote the resulting round map by $\Phi_p$. A stationary price profile satisfies $p^*=\Phi_p(p^*)$. Under a fixed reference vector $\bar p$, $X=\bar p-p$ is an exact change of coordinates for this map, including for nonlinear best responses.

The data use the immediately preceding quote as the reference. To see when a recurrence in such changes inherits the level dynamics, index consecutive observations at the same phase of a fixed schedule by $k$ and let $c_k=p_{k-1}-p_k$. With background conditions fixed,

$$
c_{k+1}=\Phi_p(p_{k-1})-\Phi_p(p_k).
$$

If the level round map is affine with constant derivative $J^*$, this gives $c_{k+1}=J^*c_k$ exactly. If the map is continuously differentiable, $c_{k+1}=J^*c_k+o(\|c_k\|)$ as both price profiles approach $p^*$, with $J^*=D\Phi_p(p^*)$. This follows by integrating the derivative on the segment between the two profiles. For actions observed at different phases, the relevant level differences also depend on which rival moves accumulate between a firm’s updates. A latest rival cut alone need not summarize those changes. The same cut from different starting levels can generate different responses, as [Section E.5](#fixed-reference-example) shows.

Repeating any nonzero cut each round would make its price component drift linearly, eventually leaving any bounded set of price levels. Thus a nonzero fixed point of the fitted cut map describes persistence of action sizes and has no stationary price interpretation. A structural reading of action-level slopes requires conditioning on relevant levels and shifters, or assumptions that eliminate their influence on the measured responses. Endogenous timing or forward-looking pricing would additionally require a model of adjustment opportunities or continuation profits.

### E.5 A demand example with exact quadratic responses {#fixed-reference-example}

To obtain the additive quadratic in (8) exactly, take constant marginal costs $c_i$ and profit $\pi_i=(p_i-c_i)^\top q_i(p_i,p_{-i})$. On a region with positive quantities, suppose demand is affine in own prices and each rival contributes a vector of quadratic functions.

$$
\begin{aligned}
q_i(p_i,p_{-i})&=a_i-L_i p_i+\sum_{j\ne i}w_{ij}v_{ij}(p_j),\\
v_{ij,\ell}(p_j)&=\gamma_{ij,\ell}^{\top}p_j+\tfrac12 p_j^\top Q_{ij,\ell}p_j,
\qquad \ell\in\{D,E\}.
\end{aligned}
\tag{E.6}
$$

The weights $w_{ij}$ are fixed within the market, and each $Q_{ij,\ell}$ is symmetric. Substituting the demand system in $F_i=q_i+(D_{p_i}q_i)^\top(p_i-c_i)$ gives $F_i=a_i+L_i^\top c_i+\sum_{j\ne i}w_{ij}v_{ij}(p_j)-(L_i+L_i^\top)p_i$. If $L_i+L_i^\top$ is positive definite and the solution is interior, the best response is

$$
b_i(p_{-i})=(L_i+L_i^\top)^{-1}
\left(a_i+L_i^\top c_i+\sum_{j\ne i}w_{ij}v_{ij}(p_j)\right).
\tag{E.7}
$$

Substituting (E.7) into (E.3), the change in the optimal cut from the zero-rival-cut case is $(L_i+L_i^\top)^{-1}$ times the weighted sum of $v_{ij}(\bar p_j)-v_{ij}(\bar p_j-x_j)$. In component $\ell$, that difference is

$$
(\gamma_{ij,\ell}+Q_{ij,\ell}\bar p_j)^\top x_j
-\tfrac12 x_j^\top Q_{ij,\ell}x_j.
\tag{E.8}
$$

Writing $x_j=(d_j,e_j)^\top$ gives the five rival terms in [Section 4.3.1](#roster-estimation), $d_j$, $e_j$, $d_j^2$, $e_j^2$, and $d_je_j$. The linear coefficient in (E.8) depends on the starting rival price $\bar p_j$ when $Q_{ij,\ell}\bar p_j$ varies. The equal rival weights in [Section 4.3.1](#roster-estimation) can enter (E.6) as an additional restriction on demand.

Linear demand in all prices sets $Q_{ij,\ell}=0$ and gives linear response curves. For two firms with one product each and demand $q_i=a_i-\ell_i p_i+\gamma_{ij}p_j$, the best response is $(a_i+\ell_i c_i+\gamma_{ij}p_j)/(2\ell_i)$. Its slope in levels and signed cuts is $\gamma_{ij}/(2\ell_i)$.

\newpage

## Appendix F. Regression tables and response curves {#fuel-results-appendix}

### F.1 Reading the reciprocal curves

Each axis gives one brand's cut, as in [Figure 1](#reciprocal-response-figure). With two fuels, each brand pair has four panels, one per fuel combination. We hold the other coordinates at the full-system equilibrium. The marked intersection is its projection, and the bands show pointwise uncertainty in the fitted means at those inputs.

### F.2 What to look for in the estimates

[Tables F.1–F.2](#f-regression-tables) report the Berman-style scalar specifications. [Tables F.3–F.4](#f-pilot-tables) show all six response equations of the three-brand pilot, including the common-sample and correlated-error models. [Tables F.5–F.6](#f-pooled-tables) show directed coefficients and standard errors from the pooled fit for the roster used in the figures. The replication files provide the coefficients for all 333 observed directed brand pairs and both fuels.

[Figures F.1–F.4](#f-scalar-curves) show the scalar curves under both quote rules, and [Figures F.5–F.7](#f-pilot-curves) show the pilot curves. [Figures F.8–F.10](#f-pooled-curves) show the pooled fit for the supported three-brand market-month with the most actions, an Esso, Total Access, and TotalEnergies market in January 2026 with 146 actions. [Figures F.11–F.12](#f-system-figures) show how the fitted system transmits a simulated diesel cut and how spectral radii vary across supported markets.

\includepdf[
  pages=-,
  fitpaper=true,
  pagecommand={\thispagestyle{empty}},
  picturecommand={%
    \put(396,14){\makebox(0,0){\thepage}}%
    \put(756,586){\makebox(0,0)[r]{\DraftHeader}}%
  },
  addtotoc={1,subsubsection,3,Two-brand regression tables,f-regression-tables,3,subsubsection,3,Three-brand regression tables,f-pilot-tables,5,subsubsection,3,Pooled regression tables,f-pooled-tables,7,subsubsection,3,Two-brand scalar curves,f-scalar-curves,11,subsubsection,3,Three-brand pilot curves,f-pilot-curves,14,subsubsection,3,Pooled reciprocal curves,f-pooled-curves,17,subsubsection,3,Full-system response and stability,f-system-figures}
]{research/non-conflict/france-fuel-history/French_Fuel_Empirical_Tables_and_Figures.pdf}

\newpage

## Appendix G. Specification checks on held-out actions {#forecast-diagnostics}

We refit through 2024 and score observed actions in 2025–2026 for brand-by-anchor combinations seen in training. On 87,330 common actions, the named-rival model lowers diesel RMSE from 3.703 to 3.628 cents per liter relative to calendar and history-availability controls. E10 RMSE falls from 2.715 to 2.698. Paired anchor-bootstrap intervals for the gain over a common quadratic include zero for both fuels. This compares forecast losses. Equality of the directed coefficient blocks is a separate hypothesis.

Adding the second-most-recent rival moves reduces mean squared error by 0.127 for diesel (95 percent paired interval 0.070–0.204) and 0.063 for E10 (0.022–0.120), in squared cents per liter. The stability estimates in [Section 4.4.3](#system-stability-results) apply to the latest-move fit. A stability calculation with earlier moves would include their evolution in the state.

The minimum-price comparison uses untied rival moves within six hours and requires the previous move's before and after minimum quotes and the responder's beginning quotes for both fuels. We compare a quadratic in the change in the lowest rival brand price with the named-rival model, using the same baseline price controls. The held-out sample contains 6,076 actions in 123 markets.

The raw quadratics score worse than the price controls alone. The raw named-rival fit predicts at least one cut with absolute size above 90 cents per liter. Bounding the inputs after inspecting the raw forecasts reverses the ranking of the rival models ([Table G.1](#held-out-predictions)). In the bounded fit, the paired interval for the named-rival gain includes zero for diesel and excludes zero for E10. The ordering is sensitive to large inputs.

\Needspace{10\baselineskip}

[]{#held-out-predictions}**Table G.1. Held-out predictions with usable pre-move quotes**

| Specification | Diesel RMSE | E10 RMSE |
| --- | ---: | ---: |
| Calendar and price-level controls | 2.816 | 2.054 |
| Cheapest rival brand, raw changes | 3.077 | 2.289 |
| Named rivals, raw changes | 3.596 | 3.190 |
| Cheapest rival brand, bounded inputs | 2.747 | 2.092 |
| Named rivals, bounded inputs | 2.643 | 1.998 |

*Notes.* RMSE is in cents per liter. Bounds use the 0.5th and 99.5th percentiles of the 2010–2024 inputs. All models are scored on the same held-out actions.
