---
title: "Multidimensional Deterrence Curves"
subtitle: "Strategic Interaction Across Actors and Outcomes"
author:
  - 'Danny Klinenberg`\tabularnewline[4pt]{\footnotesize\shortstack[c]{University of California Institute\\on Global Conflict and Cooperation}}`{=latex}'
  - 'Eli Berman`\tabularnewline[4pt]{\footnotesize\shortstack[c]{Department of Economics\\UC San Diego}}`{=latex}'
  - 'Esteban Klor`\tabularnewline[4pt]{\footnotesize\shortstack[c]{Department of Economics\\Hebrew University of Jerusalem}}`{=latex}'
author-meta: "Danny Klinenberg; Eli Berman; Esteban Klor"
date: December 25, 2026
block-headings: false
colorlinks: true
linkcolor: teal!60!black
urlcolor: teal!60!black
fontsize: 11pt
papersize: letter
geometry: [left=1.05in, right=1.05in, top=1.02in, bottom=1.05in, headheight=15pt, headsep=20pt]
fontfamily: mathpazo
indent: true
abstract: |
  A conflict can escalate even when every pair of actors would dampen a disturbance in isolation. We extend deterrence curves to track how a disturbance returns through other actors and other kinds of harm. A common equilibrium can attract under one order of moves and repel along some directions under another. Even when every fixed order is stable, alternating two of them can generate instability. We give conditions under which a single stability test suffices for all sequences of rounds in which each actor updates once. These conditions cover nonnegative marginal responses and, separately, two actors who respond only to one another. We illustrate the method with 286,185 repricing actions by local fuel brands in France. Including responses across fuels raises estimated persistence in 2,506 of 2,566 comparable market-months. The fitted systems remain locally stable under arbitrary changes of move order in at least 2,521 of the 2,577 market-months with supported fixed points.

header-includes:
  - |
    ~~~{=latex}
    \usepackage{setspace,pdfpages,needspace,microtype,fancyhdr,titlesec}
    \definecolor{accent}{RGB}{18,70,73}
    \definecolor{rust}{RGB}{164,66,34}
    \usepackage{pgfplots}
    \pgfplotsset{compat=1.18}
    \usepackage[scaled=0.92]{helvet}
    \makeatletter
    \renewcommand{\@maketitle}{\newpage\null\vskip 1.4em
      \begin{center}
        {\color{accent}\LARGE\bfseries\@title\par}\vskip 1.7em
        {\setlength{\tabcolsep}{0pt}\renewcommand{\and}{\end{tabular}\hfill\begin{tabular}[t]{c}}\large
        \begin{tabular}[t]{c}\@author\end{tabular}\par}
        \vskip 1.2em{\normalsize\@date\par}
      \end{center}\par\vskip 1.0em}
    \makeatother
    \newcommand{\DraftHeader}{{\footnotesize\sffamily\bfseries\color{black!65}DRAFT}}
    \fancypagestyle{plain}{\fancyhf{}\fancyhead[R]{\DraftHeader}\fancyfoot[C]{\thepage}\renewcommand{\headrulewidth}{0pt}}
    \fancyhf{}
    \fancyhead[L]{{\footnotesize\sffamily\color{accent}Multidimensional Deterrence Curves}}
    \fancyhead[R]{\DraftHeader}
    \fancyfoot[C]{\thepage}
    \renewcommand{\headrulewidth}{0.3pt}
    \titleformat{\section}{\Large\bfseries\color{accent}}{}{0pt}{}
    \titleformat{\subsection}{\large\bfseries\color{accent}}{}{0pt}{}
    \titleformat{\subsubsection}{\normalsize\bfseries}{}{0pt}{}
    \titlespacing*{\section}{0pt}{18pt plus 3pt minus 3pt}{7pt}
    \titlespacing*{\subsection}{0pt}{14pt plus 3pt minus 3pt}{5pt}
    \titlespacing*{\subsubsection}{0pt}{12pt}{4pt}
    \AtBeginDocument{\pagestyle{fancy}\setstretch{1.17}\hypersetup{bookmarksdepth=3}}
    \AtBeginEnvironment{longtable}{\small\setstretch{1.05}}
    \setlength{\LTpre}{4pt}
    \setlength{\LTpost}{5pt}
    \setlength{\parskip}{2pt plus 1pt}
    \setlength{\parindent}{1.3em}
    \setlength{\emergencystretch}{2em}
    \widowpenalty=10000
    \clubpenalty=10000
    \displaywidowpenalty=10000
    \raggedbottom
    ~~~
---

\medskip

**JEL classifications** C62, C63, D74, L13, L81

**Keywords** deterrence, strategic interaction, response curves, local stability

\medskip

*Draft.* The empirical illustration and appendices remain under review. The results in [Appendices A](#two-actor-theorems), [B](#two-actor-proofs) and [D.4](#uniform-proof) await independent author validation.[^ai-disclosure]

[^ai-disclosure]: **AI disclosure.** In December 2026, OpenAI’s ChatGPT and Codex assisted with drafting, derivations, and illustrative figures. On December 20 and 22, Codex used GPT-6 to help develop the fuel application and profit appendix, including code for action histories, quote benchmarks, and pooled estimates. On December 23, Codex used GPT-6 to restructure the manuscript and check reported quantities against saved estimates. Codex also assisted with the theory referee revisions, numerical checks, and the present rewrite, including the results on changing schedules, their proofs, the numerical illustrations and code, and the application of the schedule tests to counts in the previous draft. The authors are responsible for the manuscript.

\newpage

## 1. Introduction {#introduction}

Consider three parties to a conflict. A disturbance fades in every pairwise exchange when the third party holds its action fixed. Can the same disturbance grow when all three respond? It can travel from A to B, from B to C, and from C back to A. Each bilateral comparison omits part of this path. A similar problem arises with only two parties if casualties on one side elicit property damage on the other and the reply to that damage affects casualties.

[Berman et al. (2026)](#ref-berman) study reciprocal responses in the Gaza–Israel conflict. Each side's deterrence curve relates the damage it experiences to the damage it inflicts at its next move. An intersection locates an equilibrium. The product of the slopes at that intersection measures how much of a small disturbance returns after both sides have acted. The distinction has a substantive consequence. A violent exchange can subside toward a persistent positive level of harm.

We extend this analysis to any finite number of actors and outcomes. Our starting point is a set of response functions. An analyst can derive them from a game or estimate how observed moves vary with recent history. We combine their derivatives in the order in which actors receive and act on information. This gives a local test of whether disturbances decay and identifies the combinations of outcomes in which they grow. The damage levels at the fixed point tell us which forms of harm, if any, have been deterred.

We distinguish two questions about timing. Would a different fixed order of moves change the conclusion? Would the conclusion survive changes of order during an episode? A three-actor example shows why the second question is harder. All thirteen ways of ordering and grouping the three moves are stable if repeated. Alternating the forward and reverse orders produces an expanding disturbance. We derive conditions under which stability under simultaneous updating guarantees convergence for every sequence of orders.

The possibility that additional actors destabilize adjustment has a precedent in the Cournot literature ([Theocharis, 1960](#ref-theocharis), [Fisher, 1961](#ref-fisher), [Hahn, 1962](#ref-hahn), [Al-Nowaihi and Levine, 1985](#ref-alnowaihi)). We draw on simultaneous and successive iteration ([Stein and Rosenberg, 1948](#ref-stein), [Varga, 2000](#ref-varga)), asynchronous updates ([Baudet, 1978](#ref-baudet)) and switching between dynamical systems ([Liberzon, 2003](#ref-liberzon)). Our contribution is to relate these tests to observable response slopes, the kinds of harm an analyst keeps separate, and the timing information needed to assess deterrence.

[Section 2](#framework) constructs a round of play. [Section 3](#properties) derives the tests. [Section 4](#fuel-application) illustrates them with diesel and gasoline prices in France. Keeping both fuels increases estimated persistence in most markets. The fitted slopes also tell us where uncertainty about move order matters for inference about local stability. [Section 5](#conclusion) returns to conflict.

\newpage

## 2. From deterrence curves to a round of play {#framework}

### 2.1 Two actors and one outcome {#scalar-response}

Let $D_a^j$ denote the damage experienced by actor $j$ immediately after action $a$. Actor A moves at $a$ and B replies at $a+1$. We measure each move by the damage it inflicts. Holding background conditions fixed gives

$$
D_a^B=R^A(D_{a-1}^A),\qquad
D_{a+1}^A=R^B(D_a^B)=R^B\bigl(R^A(D_{a-1}^A)\bigr).
$$

One round consists of a move by A followed by a move by B. At an intersection $(D^{A*},D^{B*})$, each actor reproduces the input to the other's response. Now increase the damage experienced by A slightly. To first order, A multiplies that deviation by its slope and B multiplies the result by its own slope. The size of the deviation therefore shrinks from one round to the next when

$$
\left|(R^B)'(D^{B*})(R^A)'(D^{A*})\right|<1.
$$

[Figure 1](#reciprocal-response-figure) illustrates the criterion in [Berman et al. (2026, Section 2.2)](#ref-berman). In both panels A amplifies the initial disturbance. B attenuates it sufficiently to restore the equilibrium only in the left panel.

~~~{=latex}
\par\noindent\begin{minipage}{\linewidth}
\phantomsection\label{reciprocal-response-figure}
~~~

![Reciprocal response curves with paths returning to or moving away from the same intersection.](research/theory/figures/two-player-response-curves.png){width=94% fig-alt="The two panels share an equilibrium. In the left panel successive responses converge to it. In the right panel they diverge."}

~~~{=latex}
\begin{singlespace}\itshape\let\emph\textit
~~~

**Figure 1. The same equilibrium can be stable or unstable.** Solid teal is A’s response, dashed rust is B’s response, and the arrows trace successive moves. A’s slope is 1.2 in both panels. B’s slope is 0.5 on the left and 1.1 on the right, giving full-round slopes of 0.6 and 1.32.

~~~{=latex}
\end{singlespace}
\end{minipage}\par
~~~

\newpage

### 2.2 What changes at a move? {#one-move}

Stack damage as $(D^A,D^B)$. A replaces the second coordinate and B replaces the first. At equilibrium write $J^A=(R^A)'(D^{A*})$ and $J^B=(R^B)'(D^{B*})$. The update derivatives are

$$
H_{\{A\}}=\begin{pmatrix}1&0\\J^A&0\end{pmatrix},
\qquad
H_{\{B\}}=\begin{pmatrix}0&J^B\\0&1\end{pmatrix}.
$$

A carries $D^A$ forward and overwrites $D^B$, which explains the zero second column of $H_{\{A\}}$. When A moves first, the chain rule gives

$$
J_{\mathrm{round}}=H_{\{B\}}H_{\{A\}}=\begin{pmatrix}J^BJ^A&0\\J^A&0\end{pmatrix}.
$$

The eigenvalues are the original slope product $J^BJ^A$ and a zero from the overwritten input.

### 2.3 Two actors and several outcomes {#two-actor-vector}

\begingroup
\setlength{\abovedisplayskip}{5pt}
\setlength{\belowdisplayskip}{5pt}

Let $D^j$ record the $n$ types of damage experienced by actor $j$,

$$
D^j=(D_1^j,\ldots,D_n^j)^\top\in\mathbb R_+^n.\tag{1}
$$

Each component of a reply can depend on the full vector received,

$$
D^B=R^A(D^A),\qquad D^A=R^B(D^B).\tag{2}
$$

A round starting with A returns to its initial state when

$$
D^{B*}=R^A(D^{A*}),\qquad D^{A*}=R^B\bigl(R^A(D^{A*})\bigr).\tag{3}
$$

Define the marginal response of outcome $k$ to incoming outcome $\ell$ by

$$
J_{k\ell}^j(D^j)=\frac{\partial R_k^j(D^j)}{\partial D_\ell^j}.\tag{4}
$$

Diagonal entries measure responses within an outcome. Off-diagonal entries measure responses across outcomes. Both types of slope can have either sign. Evaluating these $n\times n$ matrices at equilibrium gives

$$
H_{\{A\}}=\begin{pmatrix}I_n&0\\J^A&0\end{pmatrix},
\quad H_{\{B\}}=\begin{pmatrix}0&J^B\\0&I_n\end{pmatrix},
\quad J_{\mathrm{round}}=\begin{pmatrix}J^BJ^A&0\\J^A&0\end{pmatrix}.\tag{5}
$$

\endgroup

For two outcomes, the first diagonal entry of $M=J^BJ^A$ is
$$
M_{11}=J^B_{11}J^A_{11}+J^B_{12}J^A_{21}.
$$
The first term follows outcome 1 through both moves. The second follows a change that A transmits through outcome 2 and B returns through outcome 1. Both terms affect the return of the original disturbance. Subsequent rounds also transmit the deviations left in the other coordinates. The eigenvalues of the full derivative in (5) are those of $M$ together with $n$ zeros.

### 2.4 Actors, outcomes, and information {#general-framework}

For $N\ge2$ actors, let $x_i$ be the $m_i$-dimensional move of actor $i$ and stack the latest moves in $X=(x_1,\ldots,x_N)$, of dimension $m=\sum_i m_i$. A common move with $d$ outcomes observed by every rival gives $m=Nd$. Separate moves directed at each rival give $m=N(N-1)d$. The choice depends on the interaction. A public announcement has a single sender and many observers. Damage inflicted on different recipients can vary across recipients.

The response $R_i(X;s)$ specifies the next move of $i$ given the state and background conditions $s$. In a conflict let $D^i=g_i(X)$ denote the damage that $i$ experiences. If $z^{ji}$ records the damage from $j$ to $i$, one possibility is $g_i(X)=\sum_{j\ne i}z^{ji}$. This aggregation assumes that the identity of the sender adds no information to the response once the totals are known. Keeping separate sender blocks relaxes that assumption. When $R_i(X;s)=r_i(g_i(X);s)$, the chain rule gives
$$
D_{x_j}R_i=D_Dr_i(g_i(X);s)\,D_{x_j}g_i(X).
$$
The right factor measures how a move changes harm. The left measures the reaction to that harm. In applications with directly observed moves we can work with $R_i$ itself.

We use *response equilibrium* for a profile that reproduces every actor's move. A Nash interpretation requires mutual best responses in a specified game. If we estimate conditional mean responses, iteration instead describes a deterministic fitted system. With nonlinear responses and random innovations, iterating conditional means can differ from the expected path of the stochastic process. Identifying causal effects requires additional information about how the initial disturbance arose.

### 2.5 Who moves when? {#round-map}

A schedule partitions the actors into ordered groups $S_1,\ldots,S_q$. Everyone in a group uses the same incoming state. Each mover replaces its block with $R_i(X;s)$, and everyone else retains the previous block. Write $U_S$ for this update. Holding $s$ fixed, define a round by

$$
X^{(0)}=X,\qquad X^{(r)}=U_{S_r}(X^{(r-1)}),\quad
\Phi(X;s)=X^{(q)}.
\tag{6}
$$

When all actors move together we obtain the joint response map $\mathcal R=(R_1,\ldots,R_N)$. Singleton groups give sequential play. We hold the functions $R_i$ and conditions $s$ fixed across schedules. A later mover uses the latest available blocks. If a rule also depends on the identity of the next mover or on delays, changing the schedule may change the rule itself. Our comparisons isolate the effect of updating the same rules in different orders.

At a response equilibrium $X^*=\mathcal R(X^*;s)$ write $B=D_X\mathcal R(X^*;s)$, with blocks $B_{ij}=D_{x_j}R_i(X^*;s)$. Form $H_S=DU_S(X^*)$ by starting with the identity and replacing each moving actor's block row by its row of $B$. Every intermediate state is $X^*$, so the derivative of the round is

$$
J_{\mathrm{round}}=D_X\Phi(X^*;s)=H_{S_q}\cdots H_{S_1}.
\tag{7}
$$

For a small initial deviation $h$ and fixed horizon $k$, the deviation after $k$ identical rounds is $J_{\mathrm{round}}^kh+o(\|h\|)$. When earlier moves enter the response, add them to the state and differentiate the steps that shift those records forward ([Appendix D](#general-actor-results)). The schedule comparisons below concern responses to the current blocks, with no additional history registers.

\Needspace{10\baselineskip}

## 3. Equilibrium and adjustment {#properties}

### 3.1 Locating an equilibrium and testing its stability {#local-stability}

A response equilibrium solves $\mathcal R(X^*;s)=X^*$. A continuous joint response that maps a nonempty compact convex product set into itself has at least one such solution. For an affine response $c+BX$, the unique candidate is $(I_m-B)^{-1}c$ when the inverse exists. The candidate must still be feasible. Nonlinear responses can have several intersections. We evaluate the derivatives at each intersection separately.

**Common fixed points.** Every schedule in (6) has exactly the same fixed points. At a joint equilibrium, no actor changes its move, so every schedule returns to the initial state. Conversely, suppose a round ends where it began. Each actor updated its block exactly once. Its choice must equal its initial value because no one else could change it. The state was therefore unchanged at every step, and all the response equations hold. The argument would fail if an actor could leave its initial value and restore it later in the round.

**Local adjustment.** Let $\rho(J)$ denote the largest modulus of an eigenvalue of $J$. For a continuously differentiable round map near an interior equilibrium,
$$
\begin{aligned}
\rho(J_{\mathrm{round}})<1 &\quad\Longrightarrow\quad \text{local asymptotic stability},\\
\rho(J_{\mathrm{round}})>1 &\quad\Longrightarrow\quad \text{instability}.
\end{aligned}
$$
In the first case there is a norm in which nearby deviations contract. In the second, a cone of arbitrarily small initial deviations grows until it leaves a neighborhood. [Appendix B](#two-actor-proofs) gives both arguments, including the case of a singular derivative. When the radius equals one, the linear test alone cannot decide. For example, $z\mapsto z-\tfrac12z^3$, $z\mapsto z+\tfrac12z^3$, and $z\mapsto z$ all have derivative one at zero. Small nonzero deviations converge, diverge, and persist, respectively.

The classification in Table 1 depends on the coordinates we retain. In (5) we can follow damage to A alone at the beginning of each round. The resulting derivative $M$ omits the $n$ zero eigenvalues from the overwritten block. Both representations agree about attraction. To classify the remaining directions one must specify which state is under study. [Appendix D.3](#state-and-boundaries) gives conditions for dropping redundant coordinates.

\Needspace{13\baselineskip}

**Table 1. Local behavior around an interior equilibrium**

| Classification      | Eigenvalue moduli                | Local implication                             |
|:--------------------|:---------------------------------|:---------------------------------------------|
| Fully stable | All below one | All sufficiently small disturbances eventually die out. |
| Partially stable (saddle) | Some below and some above one, none on the unit circle | Disturbances on the stable manifold die out. Others can escape. |
| Fully unstable (repeller) | All above one | Any nonzero disturbance sufficiently close to the equilibrium eventually leaves a small neighborhood. |
| Critical | Some equal to one, none above one | The linear test is inconclusive. Higher-order terms determine whether disturbances return, persist, or grow. |
| Critical and unstable | Some equal to one and some above one | The expanding modes establish instability. |

An attracting equilibrium can still exhibit temporary amplification ([Trefethen, 1997](#ref-trefethen)). For equally scaled outcomes, the simultaneous derivative $\bigl(\begin{smallmatrix}0&2\\.2&0\end{smallmatrix}\bigr)$ doubles a deviation confined to the second coordinate in one step. Its square is $0.4I_2$. Over $K$ rounds the largest linear amplification in a chosen norm is $\max_{0\le k\le K}\|J_{\mathrm{round}}^k\|$. With outcomes in different units, that calculation requires an explicit choice of relative scales.

### 3.2 Comparing fixed orders of play {#equilibrium-comparative-statics}

A permanent shift in a response curve and a one-time disturbance to a move pose different questions. At a regular equilibrium, changing a parameter $\theta$ of the joint response shifts the equilibrium by
$$
\frac{\partial X^*}{\partial\theta}
=(I_m-B)^{-1}D_\theta\mathcal R(X^*;\theta).
$$
The inverse exists if $+1$ is absent from the spectrum of $B$. This condition allows expanding modes. A one-time disturbance leaves the response curves fixed and propagates according to (7). The distinction connects the comparative statics of [Samuelson (1947)](#ref-samuelson) and [Dixit (1986)](#ref-dixit) to the local adjustment problem.

To see where timing enters, order the rows and columns of $B$ by update group. Let $L$ contain the blocks strictly below the group diagonal and put $U=B-L$. Earlier groups have already revised their moves. Actors in the current and later groups still contribute their incoming values. The linearized round therefore solves $\Delta X^+=L\Delta X^++U\Delta X$, giving
$$
J_{\mathrm{round}}=(I_m-L)^{-1}U,\qquad
I_m-J_{\mathrm{round}}=(I_m-L)^{-1}(I_m-B).
$$
Because $I_m-L$ is block triangular with identity diagonal blocks, $\det(I_m-J_{\mathrm{round}})=\det(I_m-B)$. All schedules share the same regularity test and the same comparative statics along a regular branch. The first identity is the Gauss–Seidel form of successive updating. With $L=0$ we recover the simultaneous, or Jacobi-type, update.

**Fixed schedules.** Suppose the joint response is continuously differentiable near an interior equilibrium and every entry of $B$ there is nonnegative. For any ordered partition in which every actor moves once, let $r=\rho(B)$ and $r_S=\rho(J_{\mathrm{round}})$. Then
$$
r_S\le r\ \text{if }r<1,\qquad
r_S=1\ \text{if }r=1,\qquad
r_S\ge r\ \text{if }r>1.
$$
The inequalities are strict for irreducible $B$ with $L\ne0$ and $r\notin\{0,1\}$. [Appendix D.2](#schedule-comparisons) proves these bounds using the nonnegative splitting behind simultaneous and successive iteration. Opposite conclusions from the strict tests therefore require at least one negative marginal response. When $r=1$ the linear test remains inconclusive under every schedule.

**An order reversal.** Consider three actors, each with one move. Let $(a,b,c)$ denote deviations from an interior equilibrium. Each actor uses the latest available values in the following local rules.
$$
R_A=b-\tfrac12 c,\qquad R_B=c,\qquad R_C=a .
$$
Actor C affects A directly with a negative sign and indirectly through B with a positive sign. If C moves first, then B, then A, both paths carry the same new value of C into A's decision. C copies $a$, B copies C, and A chooses $a/2$. In the opposite order, B's incoming move still reflects an earlier value. In the common coordinate order $(a,b,c)$ the two derivatives are
$$
J_{CBA}=\begin{pmatrix}1/2&0&0\\1&0&0\\1&0&0\end{pmatrix},
\qquad
J_{ABC}=\begin{pmatrix}0&1&-1/2\\0&0&1\\0&1&-1/2\end{pmatrix}.
$$
The subscripts give the order of play, read from left to right. The first matrix has radius $1/2$. The second has characteristic polynomial $\lambda(\lambda^2+\lambda/2-1)$ and radius $(1+\sqrt{17})/4\simeq1.281$. Reversing the order changes stability even though each round consists of exactly three successive decisions and both orders have the same fixed point. Under $CBA$, the direct effect cancels half the indirect effect within the round. Under $ABC$, the two effects arrive in different rounds.

**The unit of time.** With two actors and no own-state dependence, the sequential radius in either order equals the square of the simultaneous radius. Two simultaneous steps traverse the same two links as one sequential round. For more actors there need be no single conversion between counts of links. If a round always lasts $\tau$ time units, the corresponding asymptotic factor per time unit is $\rho(J_{\mathrm{round}})^{1/\tau}$. Without durations, comparisons are per round.

\newpage

### 3.3 Which paths does a smaller model omit? {#omitted-paths}

**Holding an actor fixed.** Return to the three parties in the opening example. Suppose the simultaneous response derivative is
$$
B=\begin{pmatrix}
0&0.2&1.1\\
1.1&0&0.2\\
0.2&1.1&0
\end{pmatrix}.
$$
Holding any one actor fixed at equilibrium gives a reciprocal slope product of $1.1\times0.2=0.22$. On the same simultaneous clock as the full system, each pair has radius $\sqrt{0.22}\simeq0.469$. Yet a common deviation $(h,h,h)$ becomes $(1.3h,1.3h,1.3h)$ after one simultaneous round. Each of the larger responses has a weak direct return link and a strong indirect return path through the third party. The row sums and nonnegativity give $\rho(B)=1.3$. Every order considered here therefore gives instability by the schedule comparison.

More generally, with nonnegative $B$, the radius of a principal submatrix cannot exceed $\rho(B)$. One can fill the omitted rows and columns with zeros and apply monotonicity of the nonnegative spectral radius. Thus a single expanding pair suffices to establish instability, while testing every pair for contraction cannot establish stability. This comparison fixes the other actors at the same equilibrium. Removing a party from the interaction could change the response functions themselves.

**Holding an outcome fixed.** Take two alternating actors, each with the same response derivative
$$
J^A=J^B=
\begin{pmatrix}0.4&0.8\\0.8&0.4\end{pmatrix}.
$$
Setting the cross-outcome responses to zero gives a slope product of $0.16$ in each outcome. A deviation that raises both outcomes together grows by a factor of $1.2^2=1.44$ per round. A deviation that shifts damage from one outcome to the other shrinks by a factor of $(-0.4)^2=0.16$. Both directions mix the two outcomes. The system is a saddle in the reduced state even though each separate scalar calculation predicts convergence.

When both matrices are nonnegative, a scalar product below one in each outcome is necessary for strict contraction, as the principal-submatrix bound implies for the simultaneous map. It is insufficient in the example. With signed responses the error can also run in the other direction. Two individually expanding outcomes can form a stable system if the paths offset one another. [Proposition 1](#two-actor-theorems) and its [proof](#two-actor-proofs) give the precise result. [Appendix C](#two-dimensional-case) expresses the two-dimensional test in terms of trace and determinant.

\newpage

### 3.4 What if the order changes between rounds? {#changing-order}

An observer may know who responded during each round without knowing who moved first. Evaluating several fixed orders answers only part of the question. Let $\sigma_k$ be the ordered partition in round $k$ and $J_\sigma$ the derivative in (7) for partition $\sigma$. For $k$ rounds, the derivative along the common fixed point is
$$
J_{\sigma_k}J_{\sigma_{k-1}}\cdots J_{\sigma_1}.
\tag{8}
$$
The eigenvalues of a single factor describe what happens when that factor repeats. A different next factor can amplify the very direction in which the preceding round left the disturbance.

**An example with stable fixed orders.** Let three actors have the following joint derivative in local deviation coordinates $(a,b,c)$,
$$
B=\tfrac12
\begin{pmatrix}0&1&1\\1&0&1\\-1&-2&0\end{pmatrix}.
\tag{9}
$$
Each of the six strictly sequential orders has radius $1/2$. The simultaneous order and all six ways to put two actors in one group and the third in another also have radii below one. Yet repeating $ABC$ followed by $CBA$ gives a two-round derivative with characteristic polynomial
$$
\det(\lambda I_3-J_{CBA}J_{ABC})=\lambda(\lambda^2+\lambda-1/8).
$$
Its negative root has modulus $(2+\sqrt{6})/4\simeq1.112$. Thus a disturbance along the corresponding direction reverses sign and grows every two rounds. [Appendix D.4](#uniform-proof) gives the calculations for all thirteen schedules.

~~~{=latex}
\begin{center}
\begin{minipage}{\linewidth}
\phantomsection\label{switch-figure}
\centering
\begin{tikzpicture}
\begin{axis}[
  width=.77\linewidth,height=5.2cm,
  xlabel={Completed rounds},ylabel={Distance relative to start},
  xmin=-.15,xmax=12.3,ymin=-.055,ymax=1.85,
  xtick={0,2,...,12},ytick={0,0.5,1,1.5},
  ticklabel style={font=\footnotesize\sffamily},
  label style={font=\small\sffamily},
  tick align=outside,axis lines*=left,axis line style={black!45},
  ymajorgrids=true,grid style={black!12},
  legend style={at={(1.035,.82)},anchor=north west,draw=none,
    row sep=5pt,font=\footnotesize\sffamily,cells={anchor=west}},
  mark size=1.75pt]
\addplot+[color=rust,solid,thick,mark=*,mark options={fill=rust}] coordinates {(0,1.0000000) (2,1.0129371) (4,1.1226828) (6,1.2491208) (8,1.3894541) (10,1.5455942) (12,1.7192759)};
\addlegendentry{Alternating}
\addplot+[color=accent,solid,thick,mark=square*,mark options={fill=accent}] coordinates {(0,1.0000000) (2,0.7806247) (4,0.2393993) (6,0.0627949) (8,0.0158849) (10,0.0039829) (12,0.0009965)};
\addlegendentry{Repeat ABC}
\addplot+[color=black!56,densely dashed,thick,mark=triangle*,mark options={fill=white}] coordinates {(0,1.0000000) (2,0.4357293) (4,0.1011749) (6,0.0180696) (8,0.0078857) (10,0.0006228) (12,0.0005065)};
\addlegendentry{Repeat CBA}
\end{axis}
\end{tikzpicture}
\begin{singlespace}\raggedright\small
\textbf{Figure 2. Alternating two stable orders amplifies the disturbance.}
All three paths start from the same deviation $(1,1,1)$ in (9). At the end of every second round we divide the Euclidean distance from equilibrium by its initial value. The alternating path starts with ABC.
\end{singlespace}
\end{minipage}
\end{center}
~~~

\newpage

**A sufficient test for all orders.** Let $\mathcal R$ be continuously differentiable near an interior equilibrium. Each actor updates once per round using the latest moves and the same rule throughout. Under either condition below, small deviations decay at a uniform geometric rate for every sequence of schedules.

1. $\rho(|B|)<1$, where $|B|$ takes the absolute value of each entry.
2. There are two actors, $B_{11}=B_{22}=0$, and $\rho(B)<1$.

For nonnegative $B$, the first condition reduces to the simultaneous stability test. It can also hold for signed systems. Taking absolute values discards cancellations that the second test preserves in the two-actor case.

**Why the test works.** Under either condition we can measure distance by the largest of a set of actor-specific norms. In that measure, if every actor's deviation starts within a bound $d$, each updated block lies within a smaller bound $\gamma d$, for some $\gamma<1$. The waiting actors remain within $d$. Each subsequent mover therefore faces inputs within the original bound, and the last update leaves everyone within $\gamma d$. The argument repeats however the next round is ordered. [Appendix D.4](#uniform-proof) constructs the norms and proves the claim.

The guarantee is local and concerns the common response rules. It permits tied moves, a new sequence of groups in each round, and an order that depends on the state. It does not cover missing updates or actors reacting to stale reports. Nor does it imply that a disturbance shrinks at every step in physical units.

### 3.5 What has been deterred? {#deterrence-levels}

For a conflict, the equilibrium damage vector $g_i(X^*)$ answers a substantive question about levels. Complete deterrence means that all damage coordinates are zero. Selective deterrence means that some are zero while others remain positive. A stable equilibrium may leave all coordinates positive. For example, the quadratic responses in [Appendix A.1](#quadratic-example) yield positive human and physical damage on each side and convergence from every feasible initial state in the example.

Partial stability instead concerns the directions in which disturbances decay. In the two-outcome example, a common increase in normalized damage grows locally even though a change in its composition fades. Observing the second type of change alone could suggest de-escalation. Neither eigenvector identifies a type of harm that disappears at equilibrium.

**Zero damage.** Suppose observed damage equals a smooth response floored at zero. If the raw response is strictly negative at equilibrium for each zero coordinate, a round resets those coordinates to zero from nearby feasible states. Test stability on the remaining coordinates. A raw response of exactly zero may require a one-sided analysis. When damage is a function of moves, examine feasible perturbations near the set $g_i(X)=0$ ([Appendix D.3](#state-and-boundaries)).

\newpage

## 4. An illustration with French retail fuel prices {#fuel-application}

A town has three brands selling diesel and gasoline. If we track only the diesel cuts of two brands, we miss two ways a price change can return to its source. A third brand may respond, and a change in diesel may travel through gasoline. French fuel postings let us measure both channels in the same units. They also let us ask how much timing information we need to classify adjustment when we observe posting times but cannot see the sequence of decisions.

### 4.1 From a posting to a move {#data}

The [French government archive](https://www.prix-carburants.gouv.fr/rubrique/opendata/) records station prices and local posting times. We use diesel and SP95-E10 gasoline, measured in cents per liter. A local market is built around a pair of nearby stations with different brand labels. Other eligible stations near the pair enter the roster each month. The panel contains 286,185 brand actions in 6,365 market-months at 385 locations from August 2010 through November 2026. Between two and seven brands appear in a market-month.

We treat each local brand as an actor. A move is a vector of signed cuts, $x_i=(d_i,e_i)^\top$, with positive entries for reductions and negative entries for increases. We group consecutive changes by a brand when each gap is at most two hours and no rival intervenes. We sum the cuts for each fuel and divide by the brand's eligible outlet count. If one of two outlets cuts diesel by four cents per liter and neither changes E10, the move is $(2,0)$. We assign the same incoming history to brands posting at the same time. The brand directory dates from December 2026. Earlier affiliations and the authority to set prices can differ from these labels.

We fit the conditional mean of a brand's cut when it reprices. For a roster of $N$ brands with complete rival histories, the fitted mean takes the form
$$
\widehat R_i(X;s)=\widehat a_i(s)+
\frac{1}{N-1}\sum_{j\ne i}\widehat\Theta_{ij}
(d_j,e_j,d_j^2,e_j^2,d_je_j)^\top .
\tag{10}
$$
The intercept includes the local brand baseline and calendar effects. Each rival contributes its latest usable cut, with separate coefficients for each responding fuel. We partially pool the directed coefficients across markets. An episode ends at a change of market-month or a gap exceeding 24 hours. Within an episode a rival's latest move expires after 48 hours. [Appendix E.7](#estimation) explains how the fit retains actions with incomplete histories and how we estimate uncertainty.

\newpage

### 4.2 From observed cuts to response slopes {#fuel-response-results}

Across 49,115 episodes, 219,421 actions have a usable rival move and 170,123 have complete rival histories. For each usable observation we differentiate the fitted response with respect to the rival’s two cuts. [Table 2](#average-marginal-responses) averages the slopes over those histories. Conditional on repricing and holding other inputs fixed, the average slopes with respect to a rival’s diesel cut are 0.167 for diesel and 0.050 for E10. These are local rates of change per cent per liter.

\Needspace{9\baselineskip}

[]{#average-marginal-responses}**Table 2. Average marginal responses to a rival's price cut**

| Responding fuel | Rival cuts diesel | Rival cuts E10 |
| --- | ---: | ---: |
| Diesel | 0.167 (0.0066) | 0.035 (0.0061) |
| 95 percent simultaneous interval | [0.150, 0.183] | [0.020, 0.051] |
| E10 | 0.050 (0.0043) | 0.111 (0.0087) |
| 95 percent simultaneous interval | [0.040, 0.061] | [0.089, 0.133] |

*Notes.* Both cuts are in cents per liter. Entries average (E.11) over usable histories. Standard errors in parentheses cluster by anchor and condition on the penalty. Intervals adjust for four comparisons.

The average diesel-to-E10 slope is about 30 percent of the diesel-to-diesel slope. Multiplying the averages in Table 2 would splice together responses from different markets and histories. To see the role of the roster weight, consider Esso facing Total Access and TotalEnergies. At zero rival cuts, the derivative with respect to Total Access's two cuts is
$$
\widehat B_{\mathrm{Esso},\,\mathrm{Total\ Access}}(0)=
\tfrac12\begin{pmatrix}
0.3087&0.0861\\0.0903&0.2672
\end{pmatrix}.
$$
The rows are Esso's diesel and E10 responses. The columns are the rival's diesel and E10 cuts. The four coefficients come from [Tables F.5 and F.6](#f-pooled-tables). The one-half weight makes the diesel-to-diesel slope 0.154. Esso's corresponding slope with respect to TotalEnergies is 0.107. Testing equality requires the covariance of the estimates. At nonzero cuts the quadratic terms also enter each slope.

For stability we evaluate every block at the same fitted fixed point. We solve (10) for the full roster with complete histories and calendar effects set to Wednesday noon. The joint matrix has two rows and columns per brand, with zero own blocks. The four starting values in the numerical search need not find every root. We require each coordinate to fall in the intersection of the observed ranges for own actions and rival inputs. This screen cannot establish joint support.

Of 6,365 market-months, 3,232 fail the requirement of ten actions and ten usable appearances as a rival per brand. In 556 more the search finds no root within the screened ranges. Each of the remaining 2,577 yields one supported root. All subsequent comparisons condition on the relevant roots passing this screen.

\newpage

### 4.3 Comparing the paths of adjustment {#system-stability-results}

Consider a January 2026 market. In the simulation in [Figure F.11](#f-system-figures) we raise Esso’s diesel cut by half a cent per liter above its fitted fixed-point value. The deviation fades. The radius per round is 0.320 for simultaneous moves and 0.115 when Total Access moves first, followed by TotalEnergies and Esso. [Table 3](#stability-comparison-table) summarizes the supported markets.

\Needspace{12\baselineskip}

[]{#stability-comparison-table}**Table 3. Local adjustment in the fitted systems**

| Specification                                   | Market-months | Median radius |
|:-------------------------------------------------|--------------:|--------------:|
| Full simultaneous update | 2,577 | 0.379 |
| Sequential, first observed order | 2,577 | 0.152 |
| Sequential, reverse order | 2,577 | 0.152 |
| Full simultaneous update, three or more brands | 1,117 | 0.392 |
| Largest bilateral radius, same markets | 1,117 | 0.201 |
| Full simultaneous update, paired cross-fuel sample | 2,566 | 0.379 |
| Cross-fuel terms set to zero, fixed point recomputed | 2,566 | 0.334 |

*Notes.* Each row reports the median of market-month spectral radii. The first three rows use the same roots. The next two compare a full system with its largest bilateral radius at that root. The final two compare models for which both searches find a supported root.

**Following a pair.** We retain the rows and columns of each pair at the full fixed point and keep the original roster weights. Every other brand remains fixed. The full simultaneous radius exceeds the largest bilateral radius in all 1,117 market-months with three or more brands. The median of the paired gaps is 0.173. Taking the difference of the two medians in Table 3 gives a different number. Nonnegativity guarantees a weak inequality in 1,061 of these observations. The other 56 have at least one negative entry, so the ordering there is an empirical finding.

**Following one fuel at a time.** We set all terms involving the other fuel to zero in each equation, keep the remaining coefficients and solve for a new fixed point. Among the 2,566 market-months with supported roots in both specifications, the radius falls in 2,506 and rises in 60. The median paired reduction is 0.045. All 60 increases occur in systems with at least one negative entry in the full derivative. Because the evaluation point changes, even same-fuel slopes can change. The principal-submatrix bound does not order the two radii. [Figure 3](#stability-figure) displays the fitted slopes and the two distributions.

\begin{center}
\begin{minipage}{\linewidth}
\phantomsection\label{stability-figure}
\centering
\includegraphics[page=18,trim=34bp 157bp 36bp 144bp,clip,width=\linewidth]{research/non-conflict/france-fuel-history/French_Fuel_Empirical_Tables_and_Figures.pdf}
\begin{singlespace}
\itshape\raggedright
\textbf{Figure 3. Responses across fuels and persistence per round.} The left panel shows average slopes with pointwise 95 percent intervals. Table 2 adjusts for four comparisons. The right panel compares simultaneous radii at the 2,566 paired fixed points.
\end{singlespace}
\end{minipage}
\end{center}

**Uncertainty.** In a separate six-market sample with a common roster of three brands, we reject the joint exclusion of cross-fuel terms ($F(36,359)=10.72$, $p<0.001$). The simultaneous radius falls from 0.617 to 0.467 when we remove those terms and solve again. The estimated gap is 0.150 with a 95 percent episode-bootstrap interval of 0.075 to 0.200. This calculation assumes independence across episodes and concerns the fixed roster only ([Appendix E.8](#directed-response-tests)).

**Length of an episode.** Allowing up to 48 hours between groups of actions lets more moves enter the histories. The longer window yields 3,119 supported market-months, all with simultaneous radii below one. Changing the window also changes which markets enter the comparison. Among the 2,544 market-months supported under both rules, the median simultaneous radius falls from 0.379 under the 24-hour rule to 0.329 under the 48-hour rule.

\newpage

### 4.4 How much does the order matter? {#fuel-timing}

**Fixed orders.** All 2,577 supported baseline roots have radii below one under each of three fixed schedules. We compare simultaneous moves, the order in which brands first appear, and its reverse. For each of the 1,460 two-brand market-months the sequential radius equals the square of the simultaneous radius. The respective medians are 0.134 and 0.366. This identity accounts for the difference in those markets without any assumption about the time between decisions.

**Changing orders.** What if the order varies from one round to the next? [Table 4](#order-counts) gives the counts needed to apply the tests in [Section 3.4](#changing-order).

\Needspace{11\baselineskip}

[]{#order-counts}**Table 4. Supported market-months by sign of the simultaneous derivative**

| Roster | All entries nonnegative | At least one negative entry | Total |
|:--------------------------|-----------------------:|---------------------------:|-------:|
| Two brands | 1,398 | 62 | 1,460 |
| Three or more brands | 1,061 | 56 | 1,117 |
| All rosters | 2,459 | 118 | 2,577 |

*Notes.* Counts refer to the derivative of (10) at the supported baseline root. Signs refer to point estimates. The two-brand row follows by subtracting the larger rosters from the totals.

For the 2,459 systems with nonnegative derivatives, $\rho(|B|)=\rho(B)<1$. Among the other 118, the 62 two-brand systems have zero own blocks. Thus at least $2{,}459+62=2{,}521$ fitted systems (97.8 percent) converge locally for **any sequence** of the permitted schedules. The sign and roster counts alone leave 56 cases unresolved. Some of those may also satisfy $\rho(|B|)<1$. A negative entry by itself cannot establish sensitivity to timing.

**Sampling uncertainty.** The 97.8 percent lower bound applies to point estimates at the reported roots. How much uncertainty surrounds the inputs to the tests? At every supported root, the upper endpoint of the pointwise 95 percent bootstrap interval for the simultaneous radius is below one. The interval conditions on retaining a supported root. In 2,226 market-months, at least 160 of the 199 draws do so ([Appendix E.7.3](#stability-estimation)).

The intervals do not jointly establish the signs of the derivatives or stability across all markets. Estimating the share of actual markets that satisfy the tests would also require accounting for selection into the supported sample.

\newpage

### 4.5 What the illustration establishes {#interpretation}

What incentives generate the responses in Table 2? A brand could adjust both fuels because the prices jointly affect demand, because changing two prices at once saves a fixed cost, or because both fuels face a common cost shock. These mechanisms can produce similar slopes and different responses to a change in market structure.

The fitted rule describes the size of a posted change conditional on repricing. A scheduled update gives a brand an opportunity to revise its move. Actual posting histories include repeated moves and long gaps. The exercise holds the rules and roster fixed and gives each brand one update per round. It does not infer a decision clock from the time stamps.

Two features of the state limit interpretation. First, each cut uses the preceding quote as its reference. Repeating a nonzero cut makes the price drift. A stationary vector of cut sizes therefore need not represent stationary prices. Second, earlier moves improve predictions for both fuels on held-out actions ([Appendix G](#forecast-diagnostics)). The stability of a model with those lags requires a larger state that tracks how the lagged moves evolve.

Different labels can also share a pricing authority. A causal interpretation of Table 2 requires variation in a rival's price independent of the responding brand's costs, demand and unobserved incentives to reprice. [Appendix E](#profit-best-responses) derives the link to best responses under additional assumptions on profits and information. These data alone leave demand, markups and conduct unidentified.

## 5. Conclusion {#conclusion}

A disturbance can fade in every bilateral exchange and grow when all parties respond. The same problem arises when each type of harm appears to subside on its own. In both cases, the omitted responses can carry a disturbance back to its starting point.

What should an analyst of a conflict record? Suppose an attack damages property, a reply causes casualties, and a third party responds to the casualties by damaging more property. A record of casualties alone misses the first and last links. An event history that identifies who acted, who experienced each kind of damage, and what was observable at each decision would let the analyst trace that path. Estimating a causal response would also require separating reactions from common shocks.

The value of more precise timing depends on the response slopes. In the fuel illustration, those slopes imply local convergence for at least 97.8 percent of the fitted systems even if the order varies across rounds. When the tests are inconclusive, learning how the order changes can matter even if every fixed order yields the same prediction.

For deterrence, the final step is to interpret the levels of harm. A return to the same mix of casualties and property damage after a disturbance is consistent with persistent violence. A decline in one outcome can coexist with an expanding combination of outcomes. Reporting both the equilibrium damage vector and the paths by which a disturbance returns keeps these possibilities distinct.

\newpage

\begingroup
\small
\singlespacing
\setlength{\parindent}{0pt}
\setlength{\parskip}{2pt}

### Data and code availability {#data-and-code}

The [project repository](https://github.com/dklinenberg2020/multidimensional-deterrence) provides the [schedule checks](https://github.com/dklinenberg2020/multidimensional-deterrence/blob/main/research/theory/verify_response_schedules.py), [fuel archive documentation](https://github.com/dklinenberg2020/multidimensional-deterrence/tree/main/research/non-conflict/france-fuel-history) and [empirical exhibits](#fuel-results-appendix). The [government archive](https://www.prix-carburants.gouv.fr/rubrique/opendata/) uses the Open Licence and the [station directory](https://www.data.gouv.fr/datasets/referentiel-des-noms-et-enseignes-de-stations-service-enrichi-par-openstreetmap/) the Open Database Licence. The public files do not include the full pooled estimation and bootstrap outputs. Table 4 uses counts from the existing fits.

## Works Cited {#works-cited}

\everypar{\hangindent=1.3em\hangafter=1}

[]{#ref-alnowaihi}Al-Nowaihi, A., and P. L. Levine (1985). [The Stability of the Cournot Oligopoly Model: A Reassessment](https://doi.org/10.1016/0022-0531(85)90046-8). *Journal of Economic Theory* 35(2), 307–321.

[]{#ref-baudet}Baudet, G. M. (1978). [Asynchronous Iterative Methods for Multiprocessors](https://doi.org/10.1145/322063.322067). *Journal of the ACM* 25(2), 226–244.

[]{#ref-berman}Berman, E., P. B. Khadka, D. Klinenberg, and E. F. Klor (2026). [Deterrence Through Response Curves: An Empirical Analysis of the Gaza-Israel Conflict](https://www.nber.org/papers/w33273). NBER Working Paper 33273, July 2026 revision.

[]{#ref-berry}Berry, S., J. Levinsohn, and A. Pakes (1995). [Automobile Prices in Market Equilibrium](https://doi.org/10.2307/2171802). *Econometrica* 63(4), 841–890.

[]{#ref-borenstein}Borenstein, S., A. C. Cameron, and R. Gilbert (1997). [Do Gasoline Prices Respond Asymmetrically to Crude Oil Price Changes?](https://doi.org/10.1162/003355397555118) *Quarterly Journal of Economics* 112(1), 305–339.

[]{#ref-dixit}Dixit, A. (1986). [Comparative Statics for Oligopoly](https://doi.org/10.2307/2526609). *International Economic Review* 27(1), 107–122.

[]{#ref-fisher}Fisher, F. M. (1961). [The Stability of the Cournot Oligopoly Solution: The Effects of Speeds of Adjustment and Increasing Marginal Costs](https://doi.org/10.2307/2295710). *Review of Economic Studies* 28(2), 125–135.

[]{#ref-gale}Gale, D., and H. Nikaidô (1965). [The Jacobian matrix and global univalence of mappings](https://doi.org/10.1007/BF01360282). *Mathematische Annalen*, 159, 81–93.

[]{#ref-hahn}Hahn, F. H. (1962). [The Stability of the Cournot Oligopoly Solution](https://doi.org/10.2307/2296310). *Review of Economic Studies* 29(4), 329–331.

[]{#ref-horn}Horn, R. A., and C. R. Johnson (2013). [*Matrix Analysis*](https://doi.org/10.1017/CBO9781139020411), 2nd ed. Cambridge University Press.

[]{#ref-kuznetsov}Kuznetsov, Y. A. (2004). [*Elements of Applied Bifurcation Theory*](https://link.springer.com/book/10.1007/978-1-4757-3978-7), 3rd ed. Springer.

[]{#ref-lewis}Lewis, M. S. (2012). [Price Leadership and Coordination in Retail Gasoline Markets with Price Cycles](https://www.sciencedirect.com/science/article/abs/pii/S0167718711001081). *International Journal of Industrial Organization* 30(4), 342–351.

[]{#ref-liberzon}Liberzon, D. (2003). [*Switching in Systems and Control*](https://doi.org/10.1007/978-1-4612-0017-8). Birkhäuser.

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

\endgroup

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

**Proposition 1 (Cross-dimensional responses).** For $n\ge2$, the isolated-dimension conditions $|J_{ii}^A J_{ii}^B|<1$ for every $i$ are neither necessary nor sufficient for $\rho(J^B J^A)<1$.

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

### A.1 A quadratic example {#quadratic-example}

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

**Uniqueness on the feasible damage space.** On $K=[0,2]^2$, all four marginal responses are positive. The minimum response is 0.1 and the maximum is $R_1(2,2)=R_2(2,2)=1.1$. Hence $K$ is invariant under either response function. The maximum absolute row sum of the Jacobian is attained at the origin, giving

$$
\sup_{z\in K}\|J(z)\|_\infty=0.8,\qquad\sup_{z\in K}\|M(z)\|_\infty\le0.64<1.\tag{A.13}
$$

Theorem 5 gives uniqueness, including asymmetric candidates, and global convergence on $K$.

\newpage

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

\Needspace{8\baselineskip}

**Proof of Proposition 1.** For $n=2$, take identical Jacobians $J^A=J^B=C$ with

$$
C=\begin{pmatrix}.4&.8\\.8&.4\end{pmatrix}.
$$

Both isolated coefficients are $.16<1$, but $C$ has eigenvalues $1.2,-.4$, so $C^2$ has eigenvalues $1.44,.16$. This disproves sufficiency. For necessity, take instead

$$
C=\begin{pmatrix}1.2&1.2\\-1.2&-1.1\end{pmatrix}.
$$

The isolated coefficients are $1.44,1.21>1$. The trace and determinant of $C$ are $.1,.12$. Its discriminant is negative. Both eigenvalues have modulus $\sqrt{.12}$, so both eigenvalues of $C^2$ have modulus $.12<1$. For any $n>2$, append the block $.5I_{n-2}$ to each actor’s Jacobian. The extra composite eigenvalues are $.25$, leaving both counterexamples intact. These derivatives are feasible locally. Choose a strictly positive equilibrium vector and affine responses with these derivatives in a sufficiently small neighborhood. If globally nonnegative responses are required, a smooth cutoff to the positive constant equilibrium vector outside that neighborhood preserves the derivatives. $\square$

**Proof of Proposition 2.** By (A.1), the implicit function theorem ([Rudin, 1976](#ref-rudin)) gives a locally unique differentiable branch of zeros of $G(x,\theta)=x-F(x;\theta)$. Differentiating $G(x^*(\theta),\theta)=0$ yields (A.6). The other actor's comparative statics follow by differentiating $R^A(x^*(\theta);\theta)$. $\square$

\newpage

## Appendix C. The two-dimensional case {#two-dimensional-case}

\begingroup
\small
\setstretch{1.04}
\setlength{\parskip}{1pt}
\setlength{\abovedisplayskip}{5pt}
\setlength{\belowdisplayskip}{6pt}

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

The local uniqueness criterion is $1-T+\Delta\ne0$. The global P-matrix condition on a rectangular domain requires, at every feasible $x$,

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

**Table C.1. Two-dimensional equilibrium types**

| Type | Trace–determinant criterion |
|---|---|
| Fully stable | Jury inequalities (C.5) |
| Saddle | $pq<0$ |
| Repeller | $\lvert\Delta\rvert>1$, $\Delta p>0$, $\Delta q>0$ |
| Critical | $(p=0\text{ or }q=0)$ with $\lvert\Delta\rvert\le1$, or $\Delta=1$ with $\lvert T\rvert<2$ |
| Critical and unstable | $(p=0\text{ or }q=0)$ with $\lvert\Delta\rvert>1$ |

The saddle criterion follows from $pq=(1-\lambda_1^2)(1-\lambda_2^2)$. The repeller criterion follows by applying the Jury inequalities to the inverse matrix, whose trace and determinant are $T/\Delta$ and $1/\Delta$. When $p=0$ or $q=0$, one root is $+1$ or $-1$ and the other has modulus $|\Delta|$. This distinguishes the last two rows.

Complex eigenvalues arise when $T^2<4\Delta$ and have modulus $\sqrt{\Delta}$. The boundaries $p=0$, $q=0$, and $\Delta=1$ with $|T|<2$ correspond respectively to eigenvalues $+1$, $-1$, and a complex unit-modulus pair.

\endgroup

\newpage

## Appendix D. Results for $N$ actors {#general-actor-results}

**Common equilibrium set.** A joint response fixed point is fixed by every group update. Conversely, if $X^{(q)}=X^{(0)}$, the block for each actor $i\in S_r$ equals $x_i^{(0)}$ both before and after its only update. Before the update it has yet to change. Afterward it equals $x_i^{(q)}$. Thus every intermediate state is $X^{(0)}$, and each response reproduces its starting block. At a joint equilibrium the factors in (7) are therefore all evaluated at $X^*$.

**Responses with memory.** Augment the state with finite registers of past moves or states. Suppose the registers only append actual stage or round snapshots and discard the oldest entries, and each register advances at least once per round. Also suppose each actor’s response on a constant history at given background conditions is the same at any phase or under any schedule. At a fixed point of the augmented round map the recorded histories must be constant. Each move block changes at most once, so a round that returns to its initial state leaves every move block unchanged at every stage. Repeating the fixed round eventually replaces every old register entry with the same unchanged values. Conversely, any fixed point of the response evaluated on a constant history is fixed by every such schedule when paired with that history. This argument covers shifts within as well as between rounds. If recorded histories include a phase-dependent input, the constant-history condition needs to be checked for that input.

The stability derivative includes the history-shift rows. For stage maps $V_1,\ldots,V_q$ on an augmented state $Z$, it is $DV_q(Z^{(q-1)})\cdots DV_1(Z^{(0)})$, evaluated along the fixed round. In general the results below for a memoryless round do not characterize dynamics with history registers.

### D.1 Examples under different move schedules {#schedule-examples}

**A three-actor feedback loop.** Suppose each actor has one outcome. Near equilibrium A responds to C with slope $a$, B to A with slope $b$, and C to B with slope $c$. All other slopes are zero. Under simultaneous updating, the characteristic polynomial is $\lambda^3-abc$, so the spectral radius is $|abc|^{1/3}$. Under the sequential order A, B, C, an initial deviation in C returns to C as $abc$ times that deviation after one round. The two other eigenvalues of the full-round derivative are zero because the round ignores the old A and B moves. If $a=b=c=1.1$, the simultaneous spectral radius is $1.1$ and the sequential spectral radius is $1.331$. The sequential round traverses three links of this single loop and a simultaneous round traverses one. The growth factor per link is $1.331^{1/3}=1.1$ in both cases.

Now add a reverse link of slope $0.2$ to every pair. Each pair in isolation contracts, with simultaneous radius $\sqrt{0.22}$ and sequential radius $0.22$. The full simultaneous matrix is nonnegative with every row summing to $1.3$, so its spectral radius is $1.3$. The full system is also unstable under every sequential or grouped schedule by the nonnegativity result in [Section 3.2](#equilibrium-comparative-statics).

**A change in stability.** Stack the players’ deviations as $(x_A,x_B,x_C)$. Each player's response is $-0.6$ times the sum of its two rivals' deviations. The simultaneous update $H_{\{A,B,C\}}$ has zero diagonal entries and every off-diagonal entry is $-0.6$. Its eigenvalues are $-1.2,0.6,0.6$. A common deviation therefore changes sign each round and grows in magnitude. For the sequential order A, B, C, (7) gives
$$
J_{\rm round}=H_{\{C\}}H_{\{B\}}H_{\{A\}}=\begin{pmatrix}
0&-0.6&-0.6\\
0&0.36&-0.24\\
0&0.144&0.504
\end{pmatrix}.
$$
Its characteristic polynomial is $\lambda(\lambda^2-0.864\lambda+0.216)$. The two nonzero eigenvalues are complex conjugates of modulus $\sqrt{0.216}\approx0.465$. Thus the common fixed point is stable with sequential updates and unstable with simultaneous updates.

### D.2 Equilibrium properties and schedule comparisons {#schedule-comparisons}

If the continuous joint response maps a nonempty compact convex product into itself, Brouwer gives an equilibrium for every schedule. For a continuously differentiable round map, the uniqueness, local stability, and convergence proofs in [Appendix B](#two-actor-proofs) apply with $\Phi$ in place of $F$ and $D\Phi$ in place of $M$. In particular, a P-matrix derivative of $X-\Phi(X)$ on a rectangular domain guarantees at most one fixed point there. A uniform contraction bound in a common norm on a closed convex invariant set gives convergence from every point in that set. The basin defined using $\Phi$ can depend on the move schedule.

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

\newpage

### D.3 Redundant coordinates and boundary equilibria {#state-and-boundaries}

**Structural zeros and exact reduction.** After permuting the moving coordinates first, the group derivative is

$$
H_S=\begin{pmatrix}B_{SS}&B_{S,S^c}\\0&I\end{pmatrix}.
$$

The round derivative is singular exactly when at least one such $B_{SS}$ is singular. For a singleton with no own-state dependence, the group update ignores its actor’s entire incoming block. A group with simultaneous interactions or own-state dependence can have an invertible $B_{SS}$.

An exact state reduction is available when the round depends only on retained coordinates. For example, if the first group ignores a subset of its own incoming coordinates in a neighborhood, the entire round ignores them. Let $P$ project onto the retained coordinates and factor $\Phi=\Psi P$. The reduced round is $P\Psi$. The full and reduced derivatives are $D\Psi\,P$ and $P\,D\Psi$ at the respective fixed points. By the rectangular determinant identity, they have the same spectrum apart from the extra zeros in the full state. The discarded input is erased after the first round, and subsequent full states are recovered by applying $\Psi$ to the previous reduced state. If a later group has the same overwrite property, the round can be sampled immediately before that group. At a common fixed point the cyclic permutations of the Jacobian product have the same spectrum. A singular derivative alone does not imply that a coordinate can be dropped from the nonlinear state. Use the full state when such a reduction is unavailable.

**Strictly binding zero floors.** Let the update for each constrained component have the form $\max\{0,\widetilde R_{i\ell}(X)\}$ with continuously differentiable raw response $\widetilde R_{i\ell}$. At a fixed point, suppose $\widetilde R_{i\ell}(X^*)<0$ for every constrained coordinate whose value is zero. Every intermediate stage leaves $X^*$ fixed. By continuity and the finite number of stages there is a common neighborhood where each of those coordinates is reset to zero at its update, and every positive constrained coordinate uses its smooth raw response. A full round maps this neighborhood into the face with the binding coordinates zero. On that face the free coordinates of the round map are continuously differentiable near the fixed point. Because the first round brings nearby feasible initial states into the face continuously, a free-coordinate radius below one gives local asymptotic stability in the feasible state space. A radius above one gives instability along feasible perturbations in the face. With no free coordinates the entire nearby feasible state returns in one round. A binding coordinate with raw response equal to zero fails the strict condition and can require a one-sided analysis.


\newpage

### D.4 Changing schedules {#uniform-proof}

**Uniform local convergence.** Write $h_i$ for a deviation in actor $i$'s block. We first give a sufficient condition using a norm of the form
$$
\|h\|_*=\max_i\|h_i\|_i.
\tag{D.2}
$$
Suppose $\|B\|_*<1$ in its induced operator norm. Choose $\|B\|_*<\gamma<1$. Differentiability at the fixed point implies that for some $\delta>0$,
$$
\|\mathcal R(X^*+h)-X^*\|_*\le\gamma\|h\|_*
\quad\text{whenever}\quad \|h\|_*\le\delta.
$$
Hold background conditions fixed throughout. Start a round with $\|h\|_*=d\le\delta$. At the first update, each moving block has new deviation at most $\gamma d$ in its own norm. The other deviations still have norm at most $d$. By (D.2) the incoming state at the next update is again within $d$, so every updated block again has norm at most $\gamma d$. Induction through the groups bounds the entire state at the end of the round by $\gamma d$. Induction through the rounds gives $\|X_k-X^*\|_*\le\gamma^k\|X_0-X^*\|_*$. Both the neighborhood and the rate are independent of the schedule sequence. Equivalence of finite-dimensional norms gives a uniform geometric bound in any fixed norm, possibly with a multiplicative constant.

**Absolute marginal responses.** If $\rho(|B|)<1$, let $w=(I_m-|B|)^{-1}\mathbf 1$. The Neumann series gives $w\ge\mathbf 1$ and $|B|w=w-\mathbf 1<w$ entrywise. The weighted norm $\|h\|_*=\max_\ell |h_\ell|/w_\ell$, with $\ell$ indexing scalar coordinates, has form (D.2) after grouping coordinates by actor. The induced norm of $B$ is at most $\max_\ell (|B|w)_\ell/w_\ell<1$. This is the weighted maximum norm argument used in asynchronous iteration ([Baudet, 1978](#ref-baudet)).

**Two actors with zero own blocks.** Allow unequal dimensions and either sign in the cross blocks. Take $\rho(B)<t<1$ and define
$$
\|h\|_*=\sup_{k\ge0} t^{-k}\|B^kh\|_\infty .
\tag{D.3}
$$
The spectral radius formula bounds this supremum because $(B/t)^k$ tends to zero. The term at $k=0$ ensures definiteness. Shifting the index proves $\|Bh\|_*\le t\|h\|_*$. To see why (D.2) holds, write $h=E_1h_1+E_2h_2$, where $E_i$ embeds a block into the full vector with the other block zero. Even powers of $B$ are block diagonal and odd powers are block off-diagonal. Thus $B^kE_1h_1$ and $B^kE_2h_2$ have disjoint block support at every $k$. Taking maxima and then suprema gives
$$
\|h\|_*=\max_{i=1,2}\sup_{k\ge0}t^{-k}\|B^kE_i h_i\|_\infty
       =\max_{i=1,2}\|E_i h_i\|_* .
$$
These restrictions to each block furnish the required norms. The two arguments require restrictions on the Jacobian at the equilibrium only. $\square$

\Needspace{10\baselineskip}

**Verification of the switching example.** In (9) a simultaneous move uses all three original blocks. In a sequential move each new value replaces its incoming coordinate before the next actor responds. The two orders used in [Figure 2](#switch-figure) give
$$
J_{ABC}=\frac14\begin{pmatrix}0&2&2\\0&1&3\\0&-2&-4\end{pmatrix},
\qquad
J_{CBA}=\frac18\begin{pmatrix}-1&-6&0\\2&-4&0\\-4&-8&0\end{pmatrix}.
$$
Multiplication gives
$$
J_{CBA}J_{ABC}=\frac18\begin{pmatrix}0&-2&-5\\0&0&-2\\0&-4&-8\end{pmatrix}.
$$
Expanding the characteristic polynomial along the first column yields the polynomial in [Section 3.4](#changing-order). In the alternating sequence the same actor moves on either side of a round boundary. Its second update can leave its move unchanged. The model allows an update to reproduce the incoming value.

\Needspace{14\baselineskip}

**Table D.1. All fixed schedules for the linear example in (9)**

| Ordered groups                               | Characteristic polynomial                         | Radius            |
|:---------------------------------------------|:--------------------------------------------------|------------------:|
| $(ABC)$ | $(\lambda+1/2)(\lambda^2-\lambda/2+3/4)$ | $\sqrt{3/4}$ |
| $A(BC)$ and $(BC)A$ | $\lambda(\lambda^2+7/8)$ | $\sqrt{7/8}$ |
| $B(AC)$ and $(AC)B$ | $\lambda(\lambda^2+\lambda/4+5/8)$ | $\sqrt{5/8}$ |
| $C(AB)$ and $(AB)C$ | $\lambda(\lambda+1/2)(\lambda+1/4)$ | $1/2$ |
| $ABC$, $BCA$, $CAB$ | $\lambda(\lambda+1/2)(\lambda+1/4)$ | $1/2$ |
| $CBA$, $BAC$, $ACB$ | $\lambda(\lambda^2+5\lambda/8+1/4)$ | $1/2$ |

*Notes.* Read each schedule from left to right. Parentheses group simultaneous movers. Cyclic permutations preserve the characteristic polynomial of a product of equal-sized square matrices. The [verification script](https://github.com/dklinenberg2020/multidimensional-deterrence/blob/main/research/theory/verify_response_schedules.py) forms all thirteen ordered products with rational arithmetic and reproduces the coordinates in Figure 2.

\newpage

## Appendix E. Interpreting and estimating price responses {#profit-best-responses}

Sections E.1–E.5 derive price responses from a benchmark model of firm behavior. Sections E.6–E.10 document the empirical illustration in [Section 4](#fuel-application). The empirical curves describe comovement from all sources.

### E.1 A price-setting benchmark {#pricing-interpretation}

Dynamic models show how move timing can sustain price cycles ([Maskin and Tirole, 1988](#ref-maskin)). Empirical studies distinguish cycles from sticky or cost-based pricing and examine price leadership ([Noel, 2007](#ref-noel), [Lewis, 2012](#ref-lewis)). Upstream cost changes also pass through to retail fuel prices and can lead stations to move in the same direction ([Borenstein, Cameron, and Gilbert, 1997](#ref-borenstein)). The two-fuel application uses posted moves to estimate how adjustment travels across products and rivals.

A differentiated-products model could discipline the structural interpretation ([Berry, Levinsohn, and Pakes, 1995](#ref-berry)). Estimating demand would require station-by-fuel volumes, market size, and valid variation in prices, with vehicle compatibility and geography shaping the choice set. Matching demand to pricing authority under an assumed model of conduct would give markups and the profit derivatives below.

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

The two input sign changes cancel in the second derivative. The output sign in (E.3) gives $D^2 R_i=-D^2 b_i$. Within a rival's block, the second derivative gives the squares of its diesel and E10 cuts and the product of those cuts. Blocks that involve two different rivals give additional terms, such as the product of B's diesel cut and C's E10 cut. Equation (E.9) keeps interactions within each rival and adds the contributions across rivals. In markets with enough variation in joint moves, we can test that restriction by adding the cross-rival products and scoring both fits on the same held-out actions.

### E.4 Price levels and rolling cuts {#price-levels-and-cuts}

The structural dynamics operate in price levels. At each group update, moving firms replace $p_i$ by $b_i(p_{-i};z)$ and other firms retain their prices. Denote the resulting round map by $\Phi_p$. A stationary price profile satisfies $p^*=\Phi_p(p^*)$. Under a fixed reference vector $\bar p$, $X=\bar p-p$ is an exact change of coordinates for this map, including for nonlinear best responses.

The data use the immediately preceding quote as the reference. To see when a recurrence in such changes inherits the level dynamics, index consecutive observations at the same phase of a fixed schedule by $k$ and let $c_k=p_{k-1}-p_k$. With background conditions fixed,

$$
c_{k+1}=\Phi_p(p_{k-1})-\Phi_p(p_k).
$$

If the level round map is affine with constant derivative $J^*$, this gives $c_{k+1}=J^*c_k$ exactly. If the map is continuously differentiable, $c_{k+1}=J^*c_k+o(\|c_k\|)$ as both price profiles approach $p^*$, with $J^*=D\Phi_p(p^*)$. This follows by integrating the derivative on the segment between the two profiles. For actions observed at different phases, the relevant level differences also depend on which rival moves accumulate between a firm’s updates. A latest rival cut alone need not summarize those changes. The same cut from different starting levels can generate different responses, as [Section E.5](#fixed-reference-example) shows.

Repeating any nonzero cut each round would make its price component drift linearly, eventually leaving any bounded set of price levels. Thus a nonzero fixed point of the fitted cut map describes persistence of action sizes and has no stationary price interpretation. A structural reading of action-level slopes requires conditioning on relevant levels and shifters, or assumptions that eliminate their influence on the measured responses. Endogenous timing or forward-looking pricing would additionally require a model of adjustment opportunities or continuation profits.

### E.5 A demand example with exact quadratic responses {#fixed-reference-example}

To obtain the additive quadratic in (E.9) exactly, take constant marginal costs $c_i$ and profit $\pi_i=(p_i-c_i)^\top q_i(p_i,p_{-i})$. On a region with positive quantities, suppose demand is affine in own prices and each rival contributes a vector of quadratic functions.

$$
\begin{aligned}
q_i(p_i,p_{-i})&=a_i-L_i p_i+\sum_{j\ne i}w_{ij}v_{ij}(p_j),\\
v_{ij,\ell}(p_j)&=\gamma_{ij,\ell}^{\top}p_j+\tfrac12 p_j^\top Q_{ij,\ell}p_j,
\qquad \ell\in\{D,E\}.
\end{aligned}
\tag{E.6}
$$

The weights $w_{ij}$ are fixed within the market, and each $Q_{ij,\ell}$ is symmetric. Substituting the demand system in $F_i=q_i+(D_{p_i}q_i)^\top(p_i-c_i)$ gives
$$
F_i=a_i+L_i^\top c_i+\sum_{j\ne i}w_{ij}v_{ij}(p_j)-(L_i+L_i^\top)p_i.
$$ If $L_i+L_i^\top$ is positive definite and the solution is interior, the best response is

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

Writing $x_j=(d_j,e_j)^\top$ gives the five rival terms in [Section E.7.1](#roster-estimation), $d_j$, $e_j$, $d_j^2$, $e_j^2$, and $d_je_j$. The linear coefficient in (E.8) depends on the starting rival price $\bar p_j$ when $Q_{ij,\ell}\bar p_j$ varies. The equal rival weights in [Section E.7.1](#roster-estimation) can enter (E.6) as an additional restriction on demand.

Linear demand in all prices sets $Q_{ij,\ell}=0$ and gives linear response curves. For two firms with one product each and demand $q_i=a_i-\ell_i p_i+\gamma_{ij}p_j$, the best response is $(a_i+\ell_i c_i+\gamma_{ij}p_j)/(2\ell_i)$. Its slope in levels and signed cuts is $\gamma_{ij}/(2\ell_i)$.

### E.6 Data and action histories {#source-data}

**Sources.** The national archive contains 64,836,657 original price records and 19,522 station identifiers across the 20 annual files from January 2007 through December 6, 2026. The posted prices cover six fuel grades. We focus on Gazole (diesel) and SP95-E10 (E10 gasoline), using the original local posting clocks. The price ledger harmonizes units and retains unchanged postings, which can corroborate a quote without constituting a move. When multiple values disagree at the same station, fuel and clock, we flag the quote as ambiguous. The original records, including station metadata and stockout and closure declarations, remain traceable to the annual source files. [French government fuel-price archive](https://www.prix-carburants.gouv.fr/rubrique/opendata/)

\Needspace{11\baselineskip}

**Table E.1. Source variables and their use**

| Source field or record | Use in the analysis |
| --- | --- |
| Station ID, latitude, longitude, address, municipality and postcode | Link outlet records and construct geographic markets. |
| Fuel ID and grade, local posting clock, raw price | Identify diesel and E10, order reported changes, and express levels and changes in common units. |
| Stockout and closure records, including available clocks | Preserve source declarations for coverage audits. |
| Station hours, services and other XML metadata | Preserve source records for replication. |
| Station name, brand and matched coordinates from the external directory | Assign local brand labels to matched outlets. |

The source data distinguish stations by ID, while the actors in our analysis are local brand labels. We assign labels using a December 2026 station directory from Chiffrex and OpenStreetMap. Matches require a unique label by station ID and coordinates within 250 meters. The mapping is retrospective. It does not observe past changes in affiliation or whether the station operator, a franchisee, or a central office controls the price. [Station-name and brand directory](https://www.data.gouv.fr/datasets/referentiel-des-noms-et-enseignes-de-stations-service-enrichi-par-openstreetmap/)

**Geography and aggregation.** A market is anchored by two stations with different brand labels. The stations must be mutual nearest neighbors and between 0.3 and 3 kilometers apart. Each endpoint’s next closest neighbor must be at least one kilometer farther away than its partner. We form markets by calendar month and require an eligible outlet to have usable diesel and E10 prices on at least ten dates per fuel. We add eligible outlets within three kilometers of the anchor midpoint. A station qualifying for several markets joins the nearest midpoint, with anchor stations assigned to their own market. The pair identifies the recurring geographic market. The roster of eligible brands may vary across months. The screen favors separable local markets with regular reporting.

Within a market-month, we group consecutive station price changes by the same brand when no rival intervenes and the gap between successive postings is at most two hours. For each fuel we sum the changes, divide by the number of eligible outlets of that brand, and sign the result as a cut in cents per liter. A fuel with no eligible change in a recorded action contributes zero. For example, if one of two eligible outlets cuts diesel by four cents and leaves E10 unchanged, the brand’s action is $(2,0)$. Each action retains its start and end clocks and a crosswalk to the station records. Brands tied at the same reported clock have separate rows and share the incoming history. Posting clocks order actions where they differ. Decision times and what rivals observed remain unmeasured.

The resulting panel spans August 2, 2010 to November 30, 2026. It contains 286,185 actions from 500,869 station–fuel changes at 1,047 stations, representing 44 brand labels and 385 distinct anchors. About three quarters of actions occur from 2022 onward. Of the recorded actions, 184,324 change both fuels and 29,575 occur at cross-brand tied clocks.

\Needspace{10\baselineskip}

**Table E.2. Recorded actions by market-month roster size**

| Brands present | Market-months with actions | Brand actions |
| ---: | ---: | ---: |
| 2 | 4,430 | 143,981 |
| 3 | 1,167 | 62,912 |
| 4 | 483 | 46,911 |
| 5–7 | 285 | 32,381 |
| Total | 6,365 | 286,185 |

**Timing and comparable quotes.** []{#episodes-and-quotes}An episode ends at a new market-month or after a gap of more than 24 hours between action groups. The two-hour rule defines the unit of observation. The 24-hour rule governs which earlier moves can enter the response history. To inform that choice, we compare whether a rival moves next after a recorded action with whether a rival moves next at the same local clock in the same market one week earlier or later. Under the primary quote-coverage screen, the next-rival probability is 1.31 percentage points higher in the two-to-six-hour window (pointwise 95 percent market-bootstrap interval 0.80–1.87). At longer lags the comparison is sensitive to the coverage rule, and a six-hour episode leaves too few complete histories for the three-brand benchmark. We use six hours for the fast-reply comparison and check sensitivity to a 48-hour episode.

There are 176,876 strictly ordered adjacent transitions between different brands, including 38,488 within two hours. For the cheapest-rival measure we use the lowest rival brand mean price for each fuel, excluding the responding brand. Each eligible outlet among the rival brands must have a valid quote from the preceding 24 hours at the relevant boundary. Among adjacent transitions within two hours, we can calculate the cheapest rival brand price both before and after the initiating move for 16,973 diesel and 15,915 E10 observations. In 5,683 and 5,086 cases, respectively, the initiating brand’s mean price changes while the cheapest rival price stays the same. Those cases give the two price signals different empirical content.

### E.7 Estimation and inference {#estimation}

#### E.7.1 Response curves with varying rival rosters {#roster-estimation}

Index a market-month by $m$, its anchor by $b(m)$, and its brand roster by $\mathcal I_m$. The dependent variable $y_{ima}$ is responding brand $i$’s two-fuel cut at recorded action $a$. For a present rival $j$, $x_{jma^-}=(d_{jma^-},e_{jma^-})^\top$ is its latest usable move before the action group. Let $o_{jma}$ indicate that the earlier move is observed, belongs to the episode, and ended at most 48 hours earlier. Set $w_{ijm}=1/(|\mathcal I_m|-1)$ for all present rivals. The vector $z_{ma}$ contains weekday indicators and two time-of-day harmonics. Define $\phi(d,e)=(d,e,d^2,e^2,de)^\top$. We fit

$$
\begin{aligned}
y_{ima}={}&\alpha_{i,b(m)}+\Gamma z_{ma}+\eta_i q_{ima}\\
 &+\sum_{\substack{j\in\mathcal I_m\setminus\{i\}\\o_{jma}=1}}
 w_{ijm}\Theta_{ij}\phi(x_{jma^-})+\varepsilon_{ima},\\
q_{ima}={}&\sum_{j\in\mathcal I_m\setminus\{i\}}w_{ijm}(1-o_{jma}).
\end{aligned}
\tag{E.9}
$$

Each row of the $2\times5$ coefficient matrix $\Theta_{ij}$ represents one responding fuel. The brand-by-anchor intercept $\alpha_{i,b(m)}$ allows different local baselines. If A faces B alone, B gets full weight. If A faces B and C, each gets half weight. When C belongs to the roster but lacks a usable move and B’s is observed, B retains its half weight and $q_{ima}$ equals one-half. A brand outside the roster contributes neither a response term nor a missing-history indicator. This lets all recorded actions enter the fit even when some rival histories are incomplete.

We estimate the directed response matrices across markets with partial pooling. In $\Theta_{ij}=\Theta_0+A_i+C_j+D_{ij}$, $\Theta_0$ is the common response and the remaining terms are departures for the responding brand, rival brand, and directed pair. With fitted values from (E.9) on training actions $\mathcal A$, the objective is

$$
\sum_{(i,m,a)\in\mathcal A}\|y_{ima}-\widehat y_{ima}\|^2
+\lambda_A\sum_i\|A_i\|_F^2
+\lambda_C\sum_j\|C_j\|_F^2
+\lambda_D\sum_{i\ne j}\|D_{ij}\|_F^2.
\tag{E.10}
$$

The squared Frobenius norm sums the squared entries of each coefficient matrix. Inputs are scaled in units of five cents per liter for estimation. We penalize pair departures four times as heavily as either brand-level departure. We fit through 2022 and select the common penalty multiplier using 2023–2024. We then use all years to estimate the slopes and equilibrium dynamics at that penalty. [Appendix G](#forecast-diagnostics) describes the separate out-of-time checks.

\Needspace{5\baselineskip}

#### E.7.2 Marginal responses and tests {#marginal-response-inference}

Write $X$ for the latest two-fuel move of each brand in the local roster. For $i\neq j$, the derivative of the fitted response to brand $j$'s move, with coefficients expressed for inputs in cents per liter, is

$$
\widehat B_{ij,m}(X)=w_{ijm}\Theta_{ij}
\begin{pmatrix}1&0\\0&1\\2d_j&0\\0&2e_j\\e_j&d_j\end{pmatrix}.
\tag{E.11}
$$

The entry in the first row and second column is the local slope of the diesel cut with respect to the rival’s E10 cut at $(d_j,e_j)$. For example, if the diesel equation's coefficients on $e_j$, $e_j^2$, and $d_je_j$ are $\beta_E$, $\beta_{EE}$, and $\beta_{DE}$, this derivative is $w_{ijm}(\beta_E+2\beta_{EE}e_j+\beta_{DE}d_j)$. The linear coefficient alone gives the unweighted derivative at zero cuts. For a quadratic, the slope is a local rate per cent per liter. An exact one-cent change also includes the second-order term. The derivative can vary with the size and mix of the rival's cuts.

We summarize the pooled fit by evaluating (E.11) at each observed action–rival history with a usable rival move and taking the mean for each of the four fuel combinations. These are changes in the conditional mean of a brand's recorded cut. They include the roster weight and hold the other rival inputs and controls fixed. At the chosen penalty the averages are linear contrasts of the fitted coefficients. We use the anchored-market-clustered covariance for these contrasts and normal interval endpoints with Bonferroni adjustment over the four reported slopes. Inference is conditional on the selected penalty.

We separately estimate a fixed three-brand system with a complete rival history, using the full quadratic for each rival in each fuel equation. We test jointly whether all cross-fuel terms vanish, and test whether each directed rival's coefficients vanish across the two fuels. The tests use episode-clustered covariance and Holm adjustment across the six directed-link tests. This design conditions on the observed markets and treats episodes within them as independent for inference.

\Needspace{5\baselineskip}

#### E.7.3 From marginal responses to local stability {#stability-estimation}

For stability, evaluate the map with complete histories and hold the calendar controls at Wednesday noon. The own block is zero in (E.9). A roster with $N_m$ brands yields a $2N_m\times 2N_m$ simultaneous response Jacobian. Sequential updates use the corresponding $H$ matrices in (7).

For each market-month we require at least ten observed actions and ten usable appearances as a rival input per brand. We solve from four starts within the intersection of the observed coordinate ranges for own moves and rival inputs. Solutions must have residuals below the numerical tolerance and satisfy these range checks. The checks are coordinate by coordinate. The numerical procedure can miss roots and the range does not guarantee joint support.

We compute the simultaneous and two sequential radii at each supported root. The sequential orders follow the order of brands’ first recorded appearances and its reverse. These calculations isolate the consequences of the assumed schedule with the fitted responses held fixed. For the bilateral comparison, we keep only the two brands’ rows and columns at the full-system equilibrium, retaining the original weights. This is a local calculation holding other brands fixed. For the cross-fuel comparison, we set terms involving the other fuel to zero, solve for a new supported fixed point and recompute the radius.

We use a wild score bootstrap with one Rademacher multiplier per anchor, shared across episodes and fuels. For stability we follow the fitted root in each draw and form intervals conditional on the root remaining supported. The summaries are pointwise across markets. Correlation across anchors from common costs or centralized pricing could affect these intervals.

**Uncertainty and alternative specifications.** For every supported baseline market-month, the upper endpoint of the pointwise 95 percent interval for the simultaneous radius is below one, conditional on the bootstrap root remaining supported. At least 160 of 199 draws retain a supported root in 2,226 market-months. These intervals do not provide simultaneous coverage across markets.

With the 48-hour episode definition all 3,119 supported roots have radii below one under simultaneous updating. Among 2,544 market-months supported under both definitions, the median simultaneous radius is 0.379 at 24 hours and 0.329 at 48 hours. Using a common scale in cents per liter for both fuels, the baseline simultaneous Euclidean gain $\max_{0\le k\le20}\|J_{\mathrm{round}}^k\|_2$ equals one at every supported root.

**Reading a directed slope.** The slopes vary with the initial rival cut because the fitted curves are quadratic. [Tables F.5–F.6](#f-pooled-tables) report the linear, square, and interaction terms for the illustrated roster. At zero rival cuts, the fitted diesel-to-diesel slope for Esso facing Total Access is 0.154 in a three-brand market after applying its one-half rival weight. The same local slope facing TotalEnergies is 0.107. These fitted values illustrate how to read a directed coefficient. Comparing the two requires an equality restriction and the covariance of the two estimates.

### E.8 Joint tests in the fixed three-brand sample {#directed-response-tests}

The fixed roster of Esso, Total Access, and TotalEnergies gives a separate test of whether the cross-fuel and bilateral terms matter for the fitted response system. We estimate the quadratic curves for each directed pair on 2,598 complete-history actions across 360 episodes in six markets. Each directed pair contributes five coefficients to each of its two response equations. The cross-fuel exclusion sets the other fuel's linear and squared terms and the product of the two fuels to zero in each equation. The resulting 36 restrictions are jointly rejected ($F(36,359)=10.72$, $p<0.001$).

\Needspace{12\baselineskip}

[]{#directed-response-test-table}**Table E.3. Tests of zero response by directed brand pair**

| Responding brand | Rival | $F(10,359)$ | Holm-adjusted $p$ |
| --- | --- | ---: | ---: |
| Esso | Total Access | 59.97 | $<0.001$ |
| Esso | TotalEnergies | 2.42 | $0.0085$ |
| Total Access | Esso | 6.77 | $<0.001$ |
| Total Access | TotalEnergies | 10.89 | $<0.001$ |
| TotalEnergies | Esso | 4.24 | $<0.001$ |
| TotalEnergies | Total Access | 15.27 | $<0.001$ |

*Notes.* Each test sets the ten coefficients on one rival's moves to zero across both responding fuels. The tests use episode clustering and Holm adjustment across the six directed links. The working assumption is independence across episodes within the six markets.

[Table E.3](#directed-response-test-table) rejects the zero-response restriction for all six directed links at the 5 percent familywise level. This is evidence of reciprocal adjustment within the fitted three-brand system. The hypotheses concern whether a particular rival's terms contribute to the response equation. Establishing that a brand responds differently to two rivals requires testing equality of their coefficient blocks. The six-market design and its episode-level inference also limit how far the findings can be generalized. [Tables F.3–F.4](#f-pilot-tables) give the individual estimates and standard errors.

In the fixed three-brand sample, the simultaneous radius drops from 0.617 to 0.467 after excluding the cross-fuel terms and solving for the restricted fixed point. The paired difference is 0.150 (95 percent episode-bootstrap interval 0.075–0.200). The interval for the full radius is 0.561–0.681, and both sequential orders also give radii below one. These estimates connect the joint exclusion test above to the size of the feedback measured at equilibrium.

### E.9 Scalar benchmark {#scalar-fuel-benchmark}

To connect the fuel results to the original scalar framework, we estimate a pair of reciprocal curves for Intermarché and TotalEnergies separately by fuel. This is the pair with the most untied actions among two-brand markets. Following [Berman et al. (2026)](#ref-berman), the 48-hour specification includes inferred zero-change opportunities during lulls and yields 11,163 usable lagged observations. The strict quote follow-up rule yields 7,662 lagged observations without those inferred opportunities. The benchmark regresses the responding brand's cut on the previous rival cut and its square. The simple fitted reciprocal curves slope upward near the intersection. The correlated-error and earlier-move fits each use 4,454 actions in 955 episodes. They yield higher estimates of persistence, particularly for E10. Comparing them with the simple full-sample fit changes both the observations and the specification.

\Needspace{10\baselineskip}

**Table E.4. Full-round spectral radii in the two-brand benchmark**

| Specification | Diesel | E10 |
| --- | ---: | ---: |
| Simple quadratic, 48-hour episodes | 0.075 | 0.033 |
| Latest-move response with correlated errors | 0.219 | 0.244 |
| Response including earlier moves | 0.303 | 0.420 |
| Simple quadratic, strict quote follow-up | 0.115 | 0.042 |

For the simple 48-hour model, the 95 percent market-bootstrap intervals are 0.054–0.103 for diesel and 0.012–0.077 for E10. The earlier-move specification uses a lag-state Jacobian. [Tables F.1–F.2](#f-regression-tables) and [Figures F.1–F.4](#f-scalar-curves) give the underlying coefficients, standard errors, and reciprocal curves. The scalar and three-brand estimates use different samples and specifications, so their difference does not isolate the effect of adding a brand.

### E.10 Rival identity and pricing authority

Brand-by-anchor effects absorb persistent baseline differences. Calendar controls account for regular weekly and daily patterns. Neither adjustment eliminates common shocks to costs or demand across fuels. A pricing authority or ownership crosswalk would also help distinguish responses between decision-makers from common pricing decisions assigned to different labels.

The two strategic hypotheses about rival identity are distinct. A firm may give different weight to particular rivals, or it may respond to the cheapest offer. The former is about equality of directed response blocks. The latter requires variation in a named rival's price conditional on the cheapest offer and starting prices. The quote data contain cases where a rival changes its price while the cheapest offer stays fixed. These observations can help distinguish the mechanisms in a design that addresses common shocks. A cheapest-price rule is smooth in a neighborhood with a unique lowest-priced rival and can have a kink where rivals tie. Stability near such a tie requires arguments that cover the relevant branches. [Appendix G](#forecast-diagnostics) reports the descriptive quote and earlier-move checks.

\newpage

## Appendix F. Regression tables and response curves {#fuel-results-appendix}

### F.1 Reading the reciprocal curves

Each axis gives one brand's cut, as in [Figure 1](#reciprocal-response-figure). With two fuels, each brand pair has four panels, one per fuel combination. We hold the other coordinates at the full-system equilibrium. The marked intersection is its projection, and the bands show pointwise uncertainty in the fitted means at those inputs.

### F.2 What to look for in the estimates

[Tables F.1–F.2](#f-regression-tables) report the Berman-style scalar specifications. [Tables F.3–F.4](#f-pilot-tables) show all six response equations of the three-brand pilot, including the common-sample and correlated-error models. [Tables F.5–F.6](#f-pooled-tables) show directed coefficients and standard errors from the pooled fit for the roster used in the figures. The pooled model covers 333 observed directed brand pairs and both fuels.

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

Adding the second-most-recent rival moves reduces mean squared error by 0.127 for diesel (95 percent paired interval 0.070–0.204) and 0.063 for E10 (0.022–0.120), in squared cents per liter. The stability estimates in [Section 4.3](#system-stability-results) apply to the latest-move fit. A stability calculation with earlier moves would include their evolution in the state.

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
