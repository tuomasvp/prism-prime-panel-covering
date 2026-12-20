# Prime-column covering in a window of width $2^h$

**20 December 2026 · Research manuscript · Directional sign tests and bilinear cancellation**

**[PROVED] Main theorem.** On the original increasing prime list, with exact sampling of distinct prime rows, put $n=2^h$. If
$$
      \liminf_{h\to\infty}\frac{\log Y}{h}>2(\log 2)^2 ,
$$
then the centered clock $T_*/n-\log n$ is tight and every subsequential limit has a density bounded by $e^{-x}$. In particular no intervals of length $o(n)$ can retain a positive fraction of the probability. The width is of order $n$. The comparison of the actual final-prime mean to the predicted one and the full split increment at $k=2$ both converge to zero in $L^1$. These conclusions are unconditional. Proofs are in §§A, G, P, U and W.

**[PROVED under (D)]** At this same growth rate the last-prime comparison and $\Delta_2$ converge to zero in **mean square**. The aggregate signed error at depths $2$ through $\lceil\log_2h\rceil$ tends to zero. At each fixed positive integer $r$ the sufficient condition $\liminf\log Y/h>r(\log 2)^2$ gives uniform joint avoidance of $r$ prescribed words to relative error $o(1)$.

**[PROVED]** For $\log Y/h\to\infty$ the full Poisson–Gumbel law holds unconditionally. This includes $\log Y\asymp h\log h$. For $\log Y\asymp h$ the finite-order estimates below give bounds on the law and the window. For sublinear $\log Y$, the threshold
$$
        \liminf \frac{\log Y\,\log h}{h}>4(\log 2)^2
$$
suffices to remove the bounded starting correction and the upper layers down through $\lceil\tfrac12\log_2h\rceil$ with the short cutoff specified in §U. The smaller constant $2(\log 2)^2$ suffices for the bounded starting correction alone.

**[REDUCED]** In the original polynomial regime $h=Y^{a+o(1)}$, $0<a<1/2$, under (D), equation (B14) gives a necessary and sufficient signed quadratic-character comparison. The interpolated weights leave out both tested positions. Their combined absolute mass over all displayed depths is $O_{s,x}(h^3\log h)$. Equations (S1)–(S14) localize the residual using scalar differences of actual cell counts, including the requested half-depth and penultimate-prime cases.

**[OPEN]** The signed comparison has not been proved to vanish in that polynomial regime. A positive fixed ratio $\log Y/h$ does not give arbitrarily high factorial orders by the present proof. The exact lowest growth rate for the full Poisson–Gumbel law is unknown. The results are mathematical arguments and finite checks, with no assertion of independent publication review.

### Model and notation

**[PROVED] Definitions.** The height $h\to\infty$ is integral. Write $\mathcal P=(Y,2Y]\cap\mathbb P$, $P=|\mathcal P|$ and take a uniform ordered injection of $h$ primes. For every position use exactly the increasing list of primes $\ell_i\equiv17\bmod 32$ outside that interval. Bit values encode the Legendre symbols $(\ell_i/p)$, equal to $(p/\ell_i)$ by quadratic reciprocity. Put
$$
 n=2^h,\quad T=\lfloor n(\log n+x)\rfloor,\quad
 m=T/n,\quad\lambda=e^{-x},\quad \alpha=ne^{-m}.
$$
The variable $U$ counts absent labels, and $T_*$ is the first position of full coverage. Logs are natural unless subscripted. $(X)_r$ denotes a falling factorial. At depth $k$ ignore the last $k$ row coordinates, set $q=2^k$, and let $X_y$ be the count with remaining name $y$. Put
$$
       \Lambda_k=q\sum_y(1-1/q)^{X_y},\qquad
       \Delta_k=\Lambda_{k-1}-\Lambda_k,\qquad
       \Lambda_0=U,\qquad 0^0=1.
$$
The actual rate $A(\mathcal C)$ is the mean of $U$ over all unused final primes for the retained core $\mathcal C$. The letter $A$ without an argument in the growth estimates denotes a lower bound for a parameter. Put $j=\lceil\log_2 h\rceil$, $l=o(\log h)$ a nonnegative integer cutoff. At step $k$ let $S_y$ be the parent's count, $J_y$ the plus count on the actual next prime, $\Sigma_y=2J_y-S_y$ and
$$
 D_y=(q/2)\{(1-2/q)^{J_y}+(1-2/q)^{S_y-J_y}\}-q(1-1/q)^{S_y}.
$$
Use $V_h=(\sum_{S_y>l} D_y)_+$ at $k=j+1$. The hypothesis (D) is Dirichlet GRH including zeta. Each proof inherits the tag on its statement, except where an additional assumption is specified. The deterministic allocation and interpolation polynomials are evaluated on original counts. They introduce no additional randomness into the panel law.

**[PROVED] Source conventions.** References to (1)–(29) without letter prefixes are to the supplied *Prism Antipodal Load*. We use its matrix estimate (6), the transfer construction (5), the one-deletion result (14), the short-cell statements (17), (22)–(24), and the allocation bound (28). *Prism Arithmetic Covering* supplies the fixed-order mixed-difference strategy, whose extension in §A is proved here. The underlying sieve and density references appear where used. No assumption of the December conjectured limiting law is used.

## A. Arithmetic transfer on two scales

**[PROVED under (D)] Lemma A1.** Put $L=\log h$. In this section $D_h$ is either $h$ or $h/L$. Suppose that $\liminf\log Y/D_h>A>0$ and choose $c'>0$ with $c'\log 2<A$. For every fixed $H>0$ and all $s\le c'D_h$, a fraction at most $O(n^{-H})$ of the ordered distinct $s$-tuples of positions are irregular. On any regular tuple, every sign specification on every subtuple of length $u$ has probability
$$
          2^{-u}(1+O(e^{-\nu D_h}))                              \tag{A1}
$$
on the genuine next prime, even after excluding $O(h)$ specified primes. The constant $\nu>0$ may be small. Regularity is hereditary and invariant under reordering. When $2c'\log 2<A$ no exclusions of tuples are needed.

**[PROVED under (D)] Inputs.** The one-row estimate in §2 of the supplied *Prism Antipodal Load* applies also to $s=O(h)$. For clarity, write $X=\ell_T$. One has $X\asymp n h^2$ even when the deleted dyadic interval intersects this scale. For the upper bound, a sufficiently large interval $[1,Cnh^2]$ always retains either its last half when $2Y$ is below its midpoint, or at least its first quarter otherwise. Use the fixed progression prime number theorem. A squarefree product of $u$ distinct columns gives a nonprincipal quadratic character with $\log Q\le u\log X$ by reciprocity. The GRH prime estimate $O(\sqrt z\,\log^3 z\log(2Qz))$ from that section gives absolute error
$$
         O\big(Y^{-1/2}\log^4(2Y)(\log(2Y)+u\log X)\big)
$$
in any prescribed sign atom by expanding just the tested signs. This proves the all-tuple case, also when $\log Y/D_h$ is unbounded, since the bound decreases eventually in $Y$. Exclusion costs $O(h/P)$ in absolute probability. Thus it remains to consider $A D_h\le\log Y\le A' D_h$ for a fixed sufficiently large $A'$.

**[PROVED] External sieve input.** Use D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arithmetica 72 (1995), 235–275, Corollary 2, in the general coefficient form of equation (7) of *Prism Arithmetic Covering*. It bounds the sum over primitive real characters of conductor $\le Q$ of $|\sum_{j\le Z}a_j\chi(j)|^2$ by
$$
   O_\xi((QZ)^\xi(Q+Z))\sum_{ij=\square}|a_i a_j|,\qquad \xi>0.
$$
See also [the real-character inequality reproduced here](https://arxiv.org/pdf/math/0111013#page=13). The numerical constants of this input are not used in finite checks.

**[PROVED under (D)] Proof of A1.** Write $f_i(p)=(\ell_i/p)$, and for signs $e_i$ use the normalized atom $F(I)=\mathbb E_p\prod_{i\in I}(1+e_i f_i(p))$ on the whole pool. For disjoint index sets $I,D$ let
$$
 \Delta_D F(I)=\mathbb E_p\prod_{i\in I}(1+e_i f_i(p))
                           \prod_{i\in D}e_i f_i(p).
$$
For an ordered set $S$, classify each product term by its last $b$ selected indices, where $b$ is a fixed integer to be chosen. This gives
$$
 F(S)=\sum_{|D|<b}\Delta_D F(\varnothing)
       +\sum_{|D|=b}\Delta_D F(\{i\in S:i<\min D\}).              \tag{A2}
$$
The sums are over subsets of $S$. At a first violation of $|F(S)-1|\le e^{-\nu D_h}$ all proper initial products have mean at most 2. All nonconstant terms of order below $b$ are negligible by the one-character bound. Thus some order-$b$ term exceeds $e^{-2\nu D_h}$ in absolute value, since the number of terms is polynomial in $h$ for fixed $b$.

Freeze the initial positions in this term. Write $w(p)$ for their product of atom factors. Then $P^{-1}\sum w^2\le2^{|I|+1}\le2e^{c'D_h\log2}$. The selected $b$ positions vary over distinct columns. Set $Q=X^b$, $l_0=\lceil\log Q/\log(2Y)\rceil$, $Z=(2Y)^{l_0}$. Apply the sieve to the $l_0$th power of $P^{-1}\sum_p w(p)\chi(p)$. Its square-product sum is bounded by $(2l_0-1)!!(\sum w^2/P^2)^{l_0}$ by pairing the $2l_0$ prime factors. Every unordered set of $b$ positions gives a distinct primitive quadratic character. Hence the fraction of bad choices is at most
$$
 \ll_{\xi,b}
 \frac{b!}{(T-|I|)_b}(QZ)^\xi(Q+Z)
     \left(\frac{4 l_0\exp((c'\log 2+4\nu)D_h)}P\right)^{l_0}.
                                                                    \tag{A3}
$$
Conditioning on other frozen positions replaces the denominator by at worst $(T-s)_b$. With $l_0=O_b(1+L)$, $P\asymp Y/\log Y$, the factor $Z/P^{l_0}$ costs $\exp(o(h))$. The log of (A3) is at most
$$
 -b\log n\left(1-2\xi-\frac{c'\log2+4\nu}{A}\right)
   +\xi\log(2Y)+(c'\log2+4\nu)D_h+o(h).
$$
Choose $\nu,\xi$ with positive parenthesis and enough margin for removing rows. All sign specifications on all subtuples cost at most $3^s$ times a polynomial for the choices of the last $b$ indices. Choose $b$ large enough to beat this and $n^H$. This proves A1. In fact (A3) also holds up to a factor $\exp(o(h))$ for positions restricted separately to specified sets of size $\ge T\exp(-O(1+L))$, sampled distinctly and uniformly from their product. To see it, freeze all but the selected $b$ positions and use the smallest allowed class minus $s$ in the denominator. This last observation will be used for restricted comparisons.

### Normalized moments and the choice of a cap

**[PROVED under (D)] Lemma A2.** Let $q=2^k\le h^{C_0}$ for fixed $C_0$. Consider a fixed number $g\ge1$ of distinct labels on $d=h-k$ rows, and let $X_a$ count their occurrences individually, $M=gqm$, $m=T/n$. Put $B_*=\lceil M h^{C_*}\rceil$ when $D_h=h/L$, and $B_*=\lceil C_*M\rceil$ when $D_h=h$ and $q$ is bounded. For either case, fix $0<c<c'$ as in A1. Take $C_*$ sufficiently large for any desired saving $H$. For $X_a^\#=\min(X_a,B_*)$, all products of their normalized counts $X_a^\#/(qm)$ through order $\lfloor cD_h\rfloor$ have expectations given to error $O(n^{-H})$ by
$$
  \mathfrak T F=
     \sum_{D\subseteq[d],\, |D|\le u_0}
       \sum_{I\subseteq D}(-1)^{|D|-|I|}\mathbb E_I F ,
       \qquad u_0=\lceil C_2 h/D_h\rceil .                       \tag{A4}
$$
In each comparison only $I$ remains a true injection. Independent fair bits in the other slots evaluate the polynomial at the original positions without clipping. The chance of clipping is $O(n^{-H})$. If $2c'\log 2<A$, the same result holds on raw counts, without a cap. For $D_h=h$ the absolute mass of the coefficients is polynomial in $h$, and for $D_h=h/L$ it is $\exp(O(L^2))$. Their signed sum is one.

**[PROVED under (D)] Proof.** On $v\le c'D_h$ distinct regular positions each slot tests a prescribed sign pattern. Put $f_j=2^v\mathbf1_{\rm match}-1$. The mean over the pool is $O(e^{-\nu D_h})$ and its second moment is at most $3\cdot2^v$. On $u$ active slots the injection average of their product is the coefficient of $\prod z_j$ in $\prod_{p\in\mathcal P}(1+\sum_j z_j f_j(p))$ divided by $(P)_u$. Take radii $e^{\nu' D_h}/P$ with $0<\nu'<\nu$ and $2\nu'+c'\log2<A$. The log modulus is bounded above by
$$
 O(u e^{-(\nu-\nu')D_h})+O(u^2 2^v e^{2\nu'D_h}/P)=o(u)
$$
by $\log|1+z|\le\Re z+|z|^2/2$. Also $P^u/(P)_u=\exp(O(h^2/P))$. Thus truncating the centered slot terms after $u_0$ costs at most $\sum_{u>u_0}\binom hu(e^2 e^{-\nu'D_h})^u$. Choose $C_2$ large for any fixed power saving. Expanding the retained centered terms proves (A4) on regular position tuples. This is a calculation with the exact falling factorial denominator.

In a comparison with fixed exposed rows, every type has $T2^{-|I|}(1+O(n^{-1/2+o(1)}))$ positions when $\log Y\le h^2$, by the same prime bound at the column scale using the fixed progression twists. The excluded dyad may lie inside the column interval. Subtract its actual intersecting segment using the prime estimate at its two endpoints, each at most $X$. The empty product gives the exact total $T$. A product of distinct row primes with a progression twist is nonprincipal and has log conductor $O(|I|\log Y+1)$. For $\log Y>h^2$ the all-tuple atom estimate already permits $u_0=0$ at any fixed requested saving. The density of irregular tuples in a restored comparison is $O(n^{-H'})$ for any fixed $H'$ by the restricted-class observation after (A3). Indeed, conditional on the specified matches, the distinct ordered positions are uniform in the product of the required types subject to distinctness. Each normalized factorial comparison has size at most $(1+O(n^{-1/2+o(1)}))^v$. This justifies restoration under the short sum without multiplying the irregular fraction by $2^{vu_0}$.

For completeness let $X_*=\sum_a X_a$. Count first irregular extensions of regular subsets of matched positions. The chance that the first $v$ regular positions all match some of the $g$ names is at most $2(g2^{-d})^v$, by the unrestricted nonnegative product bound divided by $(P)_d/P^d$. Thus the probability of any irregular hit through $s'=\lfloor c'D_h\rfloor$ is at most
$$
 2T n^{-H'}\sum_{v<s'} M^v/v! .
$$
This is $n^{-H'+O(1)}$. In the bounded-$q$ case use $e^M$, and in the polynomial-$q$, $D_h=h/L$ case use $(1+M)^{s'+1}$. On an irregular history a normalized clipped monomial costs at most $(B_*g/M)^{s'}=n^{O(1)}$. Choose $H'$ after the cap. On $X_*>B_*$, let $G_v$ count ordered regular matching $v$-tuples. Then
$$
 (B_*-v)G_v\le G_{v+1}+I_v ,
$$
where $I_v$ counts ordered first irregular extensions. After division by $M^{v+1}$ their expected cost is at most $2Tn^{-H'}/M$. Also $\mathbb E G_{s'}\le2M^{s'}$. Iteration through $s'$ from any $v\le cD_h$ gains at most $(2M/B_*)^{s'-v}$ on the last term for $B_*>2s'$. This gives arbitrary power saving by choosing $C_*$ large. For an individual tuple assignment the normalization change costs at most $g^v=n^{O(1)}$. On histories without irregular hits clipped factorials are bounded by the matching regular counts. The same iteration from $v=0$ bounds the clipping probability.

Finally the coefficient sum converting normalized ordinary powers to normalized factorial powers is at most $\exp(s(s-1)/(2qm))$ at total order $s$. For example, each partition into $s-i$ blocks is encoded by a forest of $i$ edges joining each block at its minimum, so at most $\binom{\binom s2}i$ partitions occur. Repetitions across incompatible labels give zero. This last coefficient cost is $n^{O(1)}$. All requested internal error exponents can be increased before transfer. In the all-tuple case there is no clipping step at all. This proves A2.


**[PROVED under (D)] Variable scale.** A1–A2 also hold for $q\to\infty$ with $q\le h^{C_0}$ and $D_h=h/\log q$, replacing the cap by $\lceil M q^{C_*}\rceil$. Indeed $l_0,u_0=O(1+L)$ still, and $\sum_{v\le s'}M^v/v!\le(s'+1)(e M/s')^{s'}$ eventually since $M/s'\asymp q\log q$. Its log is $O(h)$. Both the cap cost and the logarithm of the extension saving are of order $C_* h$. The signed mass is at most $\exp(O(L^2))$. For simultaneous first and second moments of an empirical average use a common cap, taking the larger of the choices for one and two cells throughout.

### The starting Laplace transform

**[PROVED under (D)] Lemma A3.** If $\liminf\log Y/h>0$, then for each fixed $r$ and sufficiently large fixed $K$, $q=2^K$, any $r$ distinct targets on $h-K$ rows and their total count $X_*$ satisfy
$$
 \mathbb E(1-z/q)^{X_*}=e^{-zrm}(1+O(e^{-c_3 h})),
       \qquad 0\le z\le1.                                        \tag{A5}
$$
The result holds also for $0\le z\le2$ by increasing $K$. Here $c_3>0$ may depend on the fixed parameters.

**[PROVED under (D)] Proof.** Take an even $p\sim c_4 h$ with $2c_4\log 2<\liminf\log Y/h$ and slack. Use the raw version of A2. Set $M=qrm$, $u=-\log(1-z/q)$, $v=u\sqrt M$. In each comparison $X_*$ is a sum of independent Bernoulli variables with mean $M(1+O(n^{-1/2+o(1)}))$, each success probability at most $O_{K,r,C_2}(1/n)$. Thus its transform in (A5) is $e^{-zrm}(1+O(n^{-1/2+o(1)}))$ by expanding the logarithm of the product. For $p\le M$,
$$
  \mathbb E_{\rm comp}|X_*-M|^p\le(C p M)^{p/2}.                 \tag{A6}
$$
Indeed use the two exponential moments at $\pm\sqrt{p/M}$, each with log $O(p)$ after centering, and $p!\le p^p$. By A2 the same bound up to the factor $h^{O(1)}$ holds for the actual count. The polynomial $(X_*/M-1)^p$ costs $2^p$ in normalized coefficients and the transfer precision can absorb $(M/p)^{p/2}$ as $K$ is fixed.

Taylor-expand $e^{-u X_*}$ through degree $p-1$ about $M$. The real remainder is at most $u^p|X_*-M|^p/p!$ because $X_*,M\ge0$. Its expected absolute cost in either calculation is at most
$$
 h^{O(1)} (C u^2 M/p)^{p/2}\le h^{O(1)}(C_r/(q c_4))^{p/2}.
$$
Choose $K$ so large that this is $O(n^{-2r-2})$. The Taylor polynomial costs at most $e^{uM}=n^{O_r(1)}$ in normalized coefficients. Take A2 with enough margin for this and (A6). Apply the signed mass bound to the comparison errors, and its coefficient sum of one to the common leading value. This proves (A5).

## L. The upper layers for sublinear log row range

**[PROVED under (D)] Theorem L.** Let $q=2^k\to\infty$, $q\le h^{C_0}$ with fixed $C_0$. If
$$
      \liminf\frac{(\log Y)(\log q)}h>2(\log 2)^2,              \tag{L1}
$$
then at the original clock there is a constant $\rho>0$ such that
$$
        \mathbb E|\Lambda_k-\lambda|=O(n^{-\rho}).               \tag{L2}
$$
The constant can be taken uniformly over ranges satisfying (L1) with a fixed positive margin. The assertion is for the raw exponential, including the extreme lower tail. If the right side of the threshold in (L1) is doubled then also $\mathbb E(\Lambda_k-\lambda)^2=O(n^{-\rho})$ for some $\rho>0$.

**[PROVED under (D)] Proof.** Choose constants $c,c'$ so
$$
     2\log 2<c<c'<\liminf\frac{(\log Y)(\log q)}{h\log 2}.
$$
Use the variable scale in A2. Let $p$ be even with $p\sim c h/\log q$ and $p\le c h/\log q$, $d=p/2$. For one cell write $M=qm$, $u=-\log(1-1/q)$, $v=u\sqrt M$, $Z=(X^\#-M)/\sqrt M$, $\gamma=n e^{-uM}\le\alpha=ne^{-m}$. Then
$$
   \mathbb E|Z|^p\le \exp(o(h))(C p)^{p/2},
   \quad \frac{v^2}{p}\asymp\frac{\log q}{q},\qquad
   \left(\frac{C v^2}{p}\right)^{p/2}
             =\exp(-(c/2+o(1))h).                               \tag{L3}
$$
For the first bound transfer $(X^\#/M-1)^p$ and use (A6) in each term. Precision absorbs $2^p(M/p)^{p/2}=n^{O(1)}$, even if $q$ grows more slowly than a power of $h$. The centered comparison log moment bound uses the type estimate, uniform since $M$ is polynomial and $p\le M$ eventually. The last identity uses $\log\log q=o(\log q)$.

Approximate the raw load per label by $P_d(Z)=\gamma\sum_{a=0}^{d-1}(-vZ)^a/a!$. Its normalized coefficient sum is at most $e^{2uM}=n^{O(1)}$. If $-vZ\le d$ the error relative to $\gamma$, in absolute units, is at most $e^d |vZ|^d/d!$. If $-vZ>d$ the polynomial itself has absolute value at most $\gamma e^d (|vZ|/d)^d$. Thus the central squared error and the exterior polynomial square have combined expectation $\le\exp(-(c/2+o(1))h)$ by (L3). The exterior probability is at most the same quantity by Markov. The true exponential on that exterior costs at most $n$ per label. Replacing the clipped exponential by the actual one costs at most $n$ times the clipping probability in first moment. It follows that
$$
 \mathbb E|n(1-1/q)^X-P_d(Z)|
   \le e^{-(c/4+o(1))h}+ n e^{-(c/2+o(1))h}+O(n^{1-H}).          \tag{L4}
$$
For squared error the exterior term instead has factor $n^2$. This gives the two stated thresholds for the approximation.

It remains to center the empirical polynomial. For a comparison in (A4), let $W_y=n(1-1/q)^{X_y}$, with no clipping in the comparison. One has, uniformly for $y\ne y'$,
$$
 \mathbb E_I W_y=\alpha(1+O(n^{-1/2+o(1)})),\quad
 \mathbb E_I W_y W_{y'}=\alpha^2(1+O(n^{-1/2+o(1)})),\quad
 \mathbb E_I W_y^4\le \exp(O_x(1+m/q))=n^{o(1)}.
$$
For each position the first two products have factors $1-p_{iy}/q$ and $1-(p_{iy}+p_{iy'})/q$, respectively, where the per-position probabilities are at most $n^{-1+o(1)}$ and their sums are $M(1+O(n^{-1/2+o(1)}))$. For the fourth moment use $1-(1-1/q)^4=4/q+O(1/q^2)$. These facts give the bounds by taking logarithms. Cauchy with the fourth moment and the exterior probability in (L3) controls the squared error of the comparison exponential on the exterior by $\exp(-(c/4+o(1))h)$. Hence the empirical polynomial has comparison mean-square deviation from $\alpha$ of order $O(n^{-\rho_1})$ for some $\rho_1>0$, since the diagonal fraction is $q/n$ and averaging is a contraction in mean square. This squared polynomial has degree at most $p$ and coefficient cost $n^{O(1)}$. Transfer it by A2 with ample margin. The signed mass is $\exp(O(L^2))=n^{o(1)}$, so a power saving survives. Finally use (L4), the triangle inequality and $\alpha=\lambda+O_x(n^{-1})$. All exponent margins are strict. This proves Theorem L.


**[PROVED under (D)] Corollary L1.** Put $j=\lceil\log_2 h\rceil$ and use the exact $V_h$ of (29) with any $l=o(L)$. Then
$$
 \liminf\frac{\log Y\,\log h}{h}>2(\log 2)^2
 \quad\Longrightarrow\quad
 \mathbb E V_h=O(n^{-\rho}) .                                    \tag{L5}
$$
In fact the two raw loads at $j,j+1$ satisfy (L2). At $j+1$ the omitted negative contributions are bounded by the parent weights on $X\le l$. Their expectation is at most $n\Pr(X\le l)$ with a uniform position-label bound. The $p$th moment estimate (L3) applied at $|Z|\ge (M-l)/\sqrt M$ gives $\Pr(X\le l)\le e^{-(c/2+o(1))h}+O(n^{-H})$. This proves (L5).

**[PROVED under (D)] Corollary L2.** For $k_1\le j$ with $2^{k_1}\to\infty$ and
$$
        \liminf\frac{\log Y\,(k_1-1)\log 2}h>2(\log 2)^2
$$
one has, for each fixed $0<s<1$,
$$
        \sum_{k=k_1}^{j}\mathbb E R_k(s)=o(1).                   \tag{L6}
$$
Here $R_k$ is the signed large-cell term of equation (22) of *Prism Antipodal Load*, defined again below. In particular $k_1=\lceil\frac12\log_2h\rceil$ works if $\liminf\log Y\,L/h>4(\log 2)^2$. If $\log Y/h$ is bounded below by a positive constant, **any divergent** $k_1\le j$ works. No constant is asserted optimal for the law.

**[PROVED] Definition and telescope.** Write $H_q(b)$ for the generating function at $s$ in the deterministic calculation of assigning $b$ objects independently and uniformly to $q$ boxes and counting empties. Let $F_k=\prod_y H_{2^k}(X_y)$ and $F_0=s^U$. For the actual next row let $B_y$ be the product of the two child factors. Put
$$
 R_k=\mathbb E_p\left[
 \prod_{S_y\le l} B_y
   \left(\prod_{S_y>l}B_y-\prod_{S_y>l}H_q(S_y)\right)\right] .
$$
Here $S_y=X_y$ before the split. This is the ordered product telescope of (22). The contribution of the other factors to $\mathbb E_p F_{k-1}-F_k$ is bounded by $s^{q-l}$ if $q>l$, since any short parent necessarily leaves at least $q-l$ empty boxes. More generally the summed short error is $o(1)$ for $l=o(L)$ by Theorem 7 of the supplied manuscript under (D). Its proof uses only a one-row estimate on $O(L)$ tested positions, with relative saving $h^{-\nu}$ for sufficiently small constant times $L$. This estimate is immediate here under (D), so it applies even for a slowly diverging $k_1$. Alternatively take $l=0$ so the short factors are deterministic. By (28) of that manuscript, uniformly on all panels,
$$
    0\le e^{-(1-s)\Lambda_k}-F_k\ll_s(1+\log q)^2/q .
$$
Together with (L2) at $k_1-1$ and $j$, the telescoping identity gives (L6).

## G. Deletion in a favorable direction

**[PROVED under (D)] Theorem G.** Let $r\ge 1$ be fixed, $m=T/n$, and suppose
$$
      \liminf_{h\to\infty}\frac{\log Y}{h}>r(\log 2)^2.
                                                               \tag{G1}
$$
Uniformly over all sets $W$ of $r$ distinct prescribed words of length $h$,
$$
 \Pr(\text{every word in }W\text{ is absent})
        =e^{-rm}(1+o(1)).
                                                               \tag{G2}
$$
In particular $\mathbb E(U)_r\to e^{-rx}$. This is an assertion for each admissible order separately. The dependence of (G1) on the order matters for the full law.

### Prefix tests and the upper tail of the number of sign requests

**[PROVED under (D)]** Write $\mu=rm$ and fix $0<\varepsilon<1/4$ so small that
$$
 (1+3\varepsilon)r(\log 2)^2<\liminf\frac{\log Y}{h}.
$$
Set $s_0=\lceil(1+\varepsilon)\mu\rceil$. Lemma A1 applies through $s_0$, with slack in the number of positions. Fix $K$ large enough for Lemma A3, independently of $h$. In this section the constants may depend on $K,r,x,\varepsilon$ and the strict gap in (G1).

For $0\le k\le K$, let $W$ now denote any $r$ distinct words of length $h-k$, let $X_k(W)$ count the columns in their union, and put
$$
 A_k(W,z)=\mathbb E(1-z/2^k)^{X_k(W)},\qquad 0\le z\le 1.
                                                               \tag{G3}
$$
Use $0^0=1$. The panel in (G3) is the corresponding marginal of the same uniform injection. For a step from $k-1$ to $k$, put $q=2^k$, $d=h-k+1$, and start with $W$ of length $d$. Choose a set $D$ of at most $r-1$ separating coordinates. Starting with an empty set, if two words are still identical on the selected coordinates, add a coordinate on which they differ. The number of equivalence classes increases at every addition. Thus such $D$ exists, including for adjacent words. Write $I=[d]\setminus D$ and $W^{-i}$ for the distinct projected words after deleting $i\in I$. Only the coordinates, not their prime values, are selected here.

For a realized $d$-row panel let $X=X_{k-1}(W)$ and let $Y_i$ count the positions with word $w^i$ for some $w\in W$, where $w^i$ flips coordinate $i$. All the words in the sets $\{w^i:w\in W\}$ for $i\in I$ are mutually distinct and outside $W$. Indeed restriction to $D$ first identifies $w$, then the changed bit identifies $i$. Hence the number of hits in the projection deleting $i$ is $X+Y_i$. For fixed $i$ the remaining rows are an ordinary uniform injection and the deleted row given them is uniform over the unused primes.

**[PROVED under (D)] Direction estimate.** For any fixed $H>0$ there is a fixed integer $b_0$ such that, except with probability $O(n^{-H})$ on the $d$-row panel, fewer than $b_0$ of the eligible directions have
$$
                Y_i>(1+\varepsilon/4)q\mu/2 .                  \tag{G4}
$$
Here and below the assertion is uniform in $W$ and $k\le K$. To verify it, take any $b_0$ directions and let $Y_*$ be the count in their union of $b_0r$ words. Its nominal mean is $M=b_0q\mu/2$. Apply the raw-moment version of Lemma A2 at even order $p\sim c_0 h$, with a fixed sufficiently small $c_0>0$ satisfying $2c_0\log 2<\liminf\log Y/h$. The coefficient sum of $(Y_*/M-1)^p$ in normalized counts is $2^p$. Choose the transfer saving to absorb this factor and $ (4/\varepsilon)^p$, leaving $O(n^{-H-2})$. In a comparison with a bounded number of exposed slots, $Y_*$ is a sum of independent Bernoulli variables of total mean $M(1+O(n^{-1/2+o(1)}))$ by the exposed-type count. Uniformly for $p\le M$,
$$
 \mathbb E_{\rm comp}|Y_*-M|^p\le (C p M)^{p/2}
$$
with an absolute $C$ for all sufficiently large $h$. Indeed at arguments $\pm\sqrt{p/M}$ the centered log moment generating function is $O(p)$ by $\log(1+u)\le u$ and the exponential Taylor bound on $[-1,1]$. The mean shift costs $o(1)$ there. Bound the absolute moment by the sum of those two exponential moments times $p!(M/p)^{p/2}$. The comparison coefficients have absolute sum $h^{O(1)}$. Thus the chance that $Y_*>(1+\varepsilon/4)M$ is bounded by
$$
      h^{O(1)}\left(\frac{16 C p}{\varepsilon^2 M}\right)^{p/2}
                            + O(n^{-H-2}).
$$
Choose $b_0$ so large that the first term is at most $n^{-H-2}$ for large $h$. The polynomial factor is harmless for each fixed $b_0$. There are at most $h^{b_0}=n^{o(1)}$ choices of the directions. If $b_0$ directions violate (G4)'s threshold then their union violates the bound just proved. This proves the direction estimate. The directional error is $O(1/h)$ at each of the fixed number of steps.

### The two evaluations of the same truncated product

**[PROVED]** After deletion of a coordinate $i\in I$ write $S=X_k(W^{-i})$. Each of its positions has a unique prescribed bit in slot $i$. Put $\tau=2z/q$. In the product giving $(1-2z/q)^X$, expand each projected position by the following finite convex combination. With weight $1-\tau$ impose no test, and with weight $\tau$ require the new bit to differ from the prescribed bit. For a subset $A$ of the $S$ positions its coefficient is $\tau^{|A|}(1-\tau)^{S-|A|}$. These weights sum to one. They only evaluate a deterministic function of the given prime signs. No prime or column is redrawn.

Let $T_i$ be the expected contribution of the successful terms with $|A|\le s_0$ on the actual panel. Conditional on the full panel, successful terms must omit every one of the $X$ hits. The other $Y_i$ positions remain free. Consequently
$$
 T_i=\mathbb E\left[(1-\tau)^X
           \Pr\{\operatorname{Bin}(Y_i,\tau)\le s_0\mid Y_i\}\right].
                                                               \tag{G5}
$$
Here a binomial probability abbreviates a finite arithmetic sum, including at $\tau=0,1$. For the comparison calculation replace only the probability that a given subset passes by $2^{-|A|}$. Its truncated expectation is exactly
$$
 T_i^0=\mathbb E\left[(1-z/q)^S
          \Pr\{\operatorname{Bin}(S,z/(q-z))\le s_0\mid S\}\right].
                                                               \tag{G6}
$$
Indeed $1-\tau+\tau/2=1-z/q$ and $(\tau/2)/(1-\tau/2)=z/(q-z)$.

**[PROVED under (D)]** In every direction obeying the upper bound complementary to (G4) the mean in (G5) is at most $(1+\varepsilon/4)\mu$, so the omitted binomial tail is $O(e^{-c\mu})$ for some $c=c(\varepsilon)>0$, by the exponential Markov inequality. The exceptional set of panels in (G4) costs $O(n^{-H})$ and the remaining bad directions cost at most $b_0/|I|$ times the same weight $(1-\tau)^X$, which is independent of the direction on this panel. Thus with $A=A_{k-1}(W,z)$,
$$
   (1-O(h^{-1}))A-O(n^{-H})
       \le \operatorname{avg}_{i\in I}T_i\le A.                 \tag{G7}
$$
The multiplicative error here is essential.

**[PROVED under (D)]** For some $\nu>0$ and every fixed requested $H$ one has
$$
             |T_i-T_i^0|\le e^{-\nu h}T_i^0+O(n^{-H}).           \tag{G8}
$$
To justify the use of Lemma A1 on positions selected by the projection, take its hereditary irregular fraction $n^{-H'}$ with $H'$ chosen below. If an irregular subset of at most $s_0$ positions in the projection occurs, choose a first offending extension of a regular $v$-subset by a further position, $0\le v<s_0$. Among regular $v$-subsets, the probability of hitting $W^{-i}$ at all $v$ positions is bounded by
$$
 r^v 2^{-(h-k)v}(1+e^{-\nu h})^{h-k}\frac{P^{h-k}}{(P)_{h-k}}
      \le 2(rq/n)^v
$$
for large $h$. This counts the injection directly by bounding the numerator with the unrestricted nonnegative product sum. The number of offending pairs before the hit requirement is at most $n^{-H'}T^{v+1}/v!$, since irregularity is invariant under reordering. Hence the total bad probability is at most
$$
      2T n^{-H'}\sum_{v<s_0}\frac{(q\mu)^v}{v!}
                  \le 2T n^{-H'}e^{q\mu}.
$$
Choose $H'>H+2+2^K r$. On the good projected panels Lemma A1 compares every selected sign request to $2^{-|A|}$ with relative error $e^{-\nu h}$, decreasing $\nu$ if necessary to account for the $h-k$ exclusions. Nonnegative coefficients give (G8) without a factor for the number of subsets. On the bad panels both truncated products are in $[0,1]$.

### Obtaining the lower bound without assuming a tilted tail

**[PROVED under (D)]** Choose $H>r+2$. First use just $T_i^0\le A_k(W^{-i},z)$, (G7) and (G8). Starting from the upper bound in Lemma A3 and descending the fixed $K$ steps gives
$$
   A_k(W,z)\le(1+o(1)) e^{-z\mu},\qquad
                  0\le k\le K,\quad 0\le z\le1 .              \tag{G9}
$$
Here $n^{-H}=o(e^{-\mu})$ because $\mu=r(\log n+x+O(1/n))$. The upper bound can equivalently be run only at the two values $1$ and $1-\eta$ below.

For the lower bound take $z=1$ in (G6). The omitted binomial tail is $O(e^{-c\mu})$ when $S\le(1+\varepsilon/4)(q-1)\mu$. For larger $S$, fix $\eta=\varepsilon/8$. The ratio of the two weights at $1$ and $1-\eta$ is $(1+\eta/(q-1))^{-S}$. By (G9) the weighted mass of this upper range is bounded by
$$
 (1+o(1))e^{-(1-\eta)\mu}
   \exp\left(-(1+\varepsilon/4)(q-1)\mu
                  \log(1+\eta/(q-1))\right)
      \le e^{-\mu-\Omega_\varepsilon(\mu)} .
$$
Indeed $(q-1)\log(1+\eta/(q-1))\ge\eta-\eta^2/2$ and $(1+\varepsilon/4)(1-\eta/2)>1$. Thus
$$
         T_i^0=A_k(W^{-i},1)+o(e^{-\mu}).                       \tag{G10}
$$
This tail argument uses only the already established upper bound. In particular it does not assume the sought relative approximation at the next finer depth.

Apply (G7), (G8), (G10) and the lower bound at $z=1$ of Lemma A3. Descending through $K$ levels gives $A_0(W,1)=(1+o(1))e^{-\mu}$ uniformly. The sum of the relative directional losses is $O_K(1/h)$, and the total additive loss from irregular panels is $O_K(n^{-H})$. Since $(n)_r e^{-\mu}\to e^{-rx}$, summing over ordered distinct target words proves (G2) and the factorial-moment assertion.

**[PROVED under (D)] Consequences.** For $\liminf\log Y/h>(\log2)^2$ the missing count is tight by its first moment. For $\liminf\log Y/h>2(\log2)^2$ its variance also converges to $e^{-x}$. If $\log Y/h\to\infty$, every fixed factorial order is available, so the factorial moment criterion gives $U\Rightarrow\operatorname{Pois}(e^{-x})$. This implies $\Pr(T_*\le T)\to\exp(-e^{-x})$ by evaluating the distribution function at $1/2$. In the moment criterion, tightness follows from order one, uniform integrability at each order follows from the next higher order, and the Poisson law is moment determinate.

**[OPEN]** At a finite value of $\liminf\log Y/h$ the argument does not give every fixed order. The favorable-direction threshold controls approximately $r m$ simultaneous single-row sign requests. This is a sufficient budget for this proof, with no claimed necessity for the Poisson law.

## P. A finite linear range that reaches the actual last-prime rate

**[PROVED under (D)] Theorem P.** Suppose
$$
             \liminf \log Y/h>2(\log 2)^2 .                       \tag{P1}
$$
For each fixed $k\ge1$, $\Lambda_k\to\lambda$ in $L^2$. In particular $\mathbb E\Delta_2^2\to0$, including every degree in the exponential. For the actual mean $A(\mathcal C)=\mathbb E_p U_p$ over the $P-h+1$ unused primes in the $(h-1)$-row core,
$$
       \mathbb E(A(\mathcal C)-\Lambda_1)^2\to0,\qquad
       \mathbb E(A(\mathcal C)-\lambda)^2\to0.                   \tag{P2}
$$
In this range $\sum_{k=2}^j\mathbb E R_k(s)\to0$ for every fixed $0<s<1$, with $j=\lceil\log_2 h\rceil$. Thus only the marked terminal term remains in (29) in this range.

**[PROVED under (D)] Proof.** For any fixed depth $k\ge1$, Theorem G's descent stops equally well at that depth. With $r=1,2$ and $z=1$ it gives $(1+o(1))e^{-rm}$ uniformly for the joint weights of $r$ distinct cells. For the diagonal we also need the upper bound with $r=1$, $z=1+\xi$ for a small fixed $\xi>0$. Use the construction (G3)–(G9) only for steps with parent $q\ge4$, so $\tau\le1$. Choose $s_0=\lceil(1+\varepsilon)m\rceil$ with $\varepsilon$ as there and $(1+\xi)(1+\varepsilon/4)<1+\varepsilon$. Then (G7) has the same tail saving, (G8) is unchanged and A3 permits $z\le2$. Thus the upper bound is $O(e^{-(1+\xi)m})$. The square of a cell's unscaled weight at $q_0=2^k$ is $(1-(2-1/q_0)/q_0)^{X_y}$, bounded by the preceding weight since $2-1/q_0\ge3/2$. Consequently the diagonal in $\mathbb E\Lambda_k^2$ costs $O(q_0n e^{-(1+\xi)m})=o(1)$ and the off-diagonal tends to $\lambda^2$. This gives the load and increment assertions.

For the rate, choose $d_0>1$ with $d_0\log 2<\liminf\log Y/h$. With probability $1-O(n^{-H})$ for arbitrary fixed $H$, **every** subset of at most $\lceil d_0h\rceil$ positions inside **any** parent at $k=1$ is regular. Apply the first-violation estimate of (G8) with one projected word and $q=2$, then take the union over $n/2$ labels. On this event the two constancy assignments on a nonempty parent of size $S\le\lceil d_0h\rceil$ give $2^{1-S}(1+O(e^{-\nu h}))$. Empty parents contribute two exactly. A larger parent requires agreement already on the first $\lceil d_0h\rceil$ positions of the parent, so its total contribution to the rate, summed across all larger parents, is at most $(1+o(1))n2^{-\lceil d_0h\rceil}$. The predicted contribution has the same upper bound. This proves
$$
       |A(\mathcal C)-\Lambda_1|
       \ll e^{-\nu h}\Lambda_1+n2^{-\lceil d_0h\rceil}             \tag{P3}
$$
on the good event. Use $A,\Lambda_1\le n$ on the complement. This proves (P2) without treating witness counts as existence events.

For $F_1$ we can use the stronger fact $\mathbb E\sum_y (2^{1-X_y})^2=o(1)$ proved by the diagonal estimate. Thus there are no empty parents with probability tending to one, and the product of the factors $1-(1-s)2^{1-X_y}$ is $e^{-(1-s)\Lambda_1}+o_{\Pr}(1)$ by the log expansion. Boundedness gives convergence in expectation. Now telescope from $j$ down to 1 using L2's proof. This gives the assertion about the sum from 2.

**[OPEN]** The convergence of the actual rate in (P2) does not identify the distribution of $U_p$ on a core. In particular, even the first two moments of the marginal count do not force a Poisson law.

## U. Unconditional conclusions and exceptional supports

**[PROVED] Theorem U.** The following statements concern the original prime list and the original injection. They require no Dirichlet GRH.

1. If $\log Y/h\to\infty$ then $U\Rightarrow\operatorname{Pois}(e^{-x})$ and $\Pr(T_*\le T)\to\exp(-e^{-x})$. This range already occurs in the supplied *Prism Last Word*, Theorem B. The argument here proceeds by the directional comparison.
2. Under (G1) there exist events of probability $1-o(1)$ on which the **conditional** factorial moments through order $r$ of the actual $U$ converge to $\lambda^u$ for $1\le u\le r$. In particular the unconditioned laws are tight already at $\liminf\log Y/h>(\log2)^2$. If $\liminf\log Y/h>r\log 2$, these moments converge also without conditioning.
3. Under (L1), $\Lambda_k\to\lambda$ in probability. In particular (L5) holds in the bounded form $\mathbb E[1-e^{-tV_h}]\to0$ for fixed $t>0$. The upper sum (L6) vanishes for $l=0$ and also when $2^{k_1}/(1+l)\to\infty$.
4. Under (P1), the actual last-prime mean $A(\mathcal C)$ and each fixed $\Lambda_k$, $k\ge1$, converge to $\lambda$ in probability, including the comparison $A-\Lambda_1\to0$. For $l=0$ the sum from 2 through $j$ in (L6) vanishes. No unconditional uniform integrability of the unbounded errors is presumed in this range.

**[PROVED] Inputs.** Besides the real-character sieve of §A, use the classical multiplicative large sieve with bound $(Z+Q^2)\sum |a_j|^2$ for the primitive characters of conductor at most $Q$, and the following standard hybrid zero-density bound. With $N_\chi(\sigma,H)$ counting nontrivial zeros in $\Re s\ge\sigma$, $|\Im s|\le H$, summed over primitive characters of conductor at most $Q$,
$$
  \sum_\chi N_\chi(1-\eta,H)
    \ll (Q^2H)^{C\eta}\log^C(2QH),\qquad 0<\eta<1/4 .             \tag{U1}
$$
An absolute $C$ suffices. This follows from Montgomery's hybrid density theorem. Its logarithmic loss is harmless here. We also use the classical unit-height zero count, the truncated explicit formula, and the classical zero-free region with Landau–Page for part of the very large $Y$ range. References are [Kedlaya, explicit formula §11.1](https://kskedlaya.org/ant/chapter-11.html), [multiplicative large sieve](https://kskedlaya.org/18.785/largesieve2.pdf), [the hybrid bound quoted in the introduction of Lemke Oliver and Thorner](https://doi.org/10.1093/imrn/rnx309), and Davenport, *Multiplicative Number Theory*, 3rd ed., for the classical exceptional zero estimates. There is no assumption excluding exceptional zeros.

### U.1. Counting two types of exceptional supports

**[PROVED]** Work first with $A D_h\le \log Y\le h^5$ in A1, where $D_h=h$ or $h/\log q$ for $q\to\infty$ at most polynomial. Fix $0<\epsilon<1/4$ small enough that $(1-\epsilon)A>c'\log2$. We split the arithmetic calculations into good and exceptional contributions as follows. There is a set $E$ of at most $n^\epsilon$ original positions and a set $B$ of at most $Y^\epsilon$ pool primes. A panel meets $B$ with probability at most $h|B|/P$. Conditional on avoiding $B$, it is a uniform injection from the complementary pool. All exceptional positions are charged back in §U.3. We never replace an exceptional column by another one.

To construct $E$, first fix the needed saving in A1. Choose the integer $b$ there large enough using the strict slack in $c'\log 2<A$ and an upper bound on the positive $\nu$ to be used. The following two calculations allow this choice independently of the precise $\nu$.

* If $Y\le X^{2b}$, use (A3). In its logarithmic bound $\xi\log(2Y)$ is at most $2b\xi\log n+o(h)$. Choose $\xi$ small enough. All terms linear in $b\log n$ then give a fixed net saving per unit $b$.
* If $Y>X^{2b}$, apply the ordinary multiplicative large sieve directly with coefficients $w(p)/P$ and length $2Y$ at modulus cutoff $X^b$. The log bound on the fraction is at most $-b\log n+(c'\log2+4\nu)D_h+O_b(\log h)$, since $\log Y\le h^5$. Both arguments apply also to weights supported on the complement of $B$ with denominator $P-|B|$.

Put $Q=X^{b+1}$, $H_0=\exp(10\nu D_h)$, $\eta=10\nu D_h/\log Y$. By (U1), for sufficiently small $\nu$ depending on the already fixed $b$, at most $n^{\epsilon/2}$ primitive characters in this range have a zero in that strip up to height $H_0$. Include in $E$ the supports of all such characters whose conductors are products of at most $b+1$ original column primes. For every other nonempty such product, the normalized prime sum on the row interval has magnitude at most $e^{-5\nu D_h}$ eventually, on reducing $\nu$ so that $\eta<1/4$ and $H_0\le Y$. Indeed subtract the explicit formula at $Y$ from that at any intermediate argument up to $2Y$. The character-dependent constant cancels. For zeros in the sum,
$$
 |(v^\rho-Y^\rho)/\rho|\ll Y^{1-\eta}/(1+|\Im\rho|),
       \qquad Y\le v\le2Y .
$$
Use integration for small imaginary part. The zero sum costs $Y^{1-\eta}\log^{O(1)}(2QH_0)$ and the truncation $O(Y\log^2(2QY)/H_0)$. Integer rounding, prime powers and partial summation cost only polynomial factors in $h$ after normalization besides the decaying powers of $Y$. This proves the claimed saving. Products containing at least one position outside $E$ cannot be among the exceptional products of length at most $b+1$.

**[PROVED]** This gives all the low-order initial differences needed in A1 on positions outside $E$. It also works simultaneously for the relative signs $(\ell_i/p)(\ell_e/p)$ for any one fixed $e\in E$ and $i\notin E$. An odd product acquires the factor at $e$ and every nonempty support still contains a position outside $E$. In the order-$b$ sieve the extra factor to power $b$ is simply absorbed into $w(p)$ without increasing its squared norm. Deleting the rows in $B$ affects atom probabilities by at most $O(h\,2^{c'D_h}Y^\epsilon/P)$ in relative units, which is covered by our choice of $\epsilon$ and a further reduction of $\nu$. The counting argument therefore proves A1 in these calculations.

**[PROVED] Construction of $B$.** Take the required slot cutoff $u_0=\lceil C_2h/D_h\rceil$ after $\nu$ has been fixed. Write $Q_1=(2Y)^{u_0}$, $l_1=\lceil 2\log Q_1/\log X\rceil$. For the original $T$ prime columns, any nonempty product of at most $u_0$ row signs is a distinct primitive quadratic character on the columns with modulus the product of those row primes. Apply the ordinary large sieve to the $l_1$th power of its normalized sum. The coefficients count ordered products of $l_1$ columns divided by $T^{l_1}$, and their square sum is at most $l_1!/T^{l_1}$ by unique factorization. The number of supports with normalized bias exceeding $e^{-\nu' D_h}$ is thus at most
$$
     2X^{l_1}l_1! T^{-l_1} e^{2\nu'D_h l_1}.
$$
Here $l_1\ll_{C_2}1+\log Y/D_h$ is at most polynomial in $h$. The log of this bound is at most $O_{C_2}(\nu'\log Y)+o(\log Y)$ since $X/T=O(h)$. Take $\nu'>0$ sufficiently small and include the primes in these supports in $B$. Then $|B|\le Y^\epsilon$. All exposed types outside $B$ have relative error $O(e^{-\nu'D_h/2})$, since their number is at most $2^{u_0}=\exp(O(L))$ and removing $E$ costs at most $n^{-1+\epsilon+o(1)}$ in relative units. Multiplication by the signs of a single exceptional column only permutes the names of the types on each fixed set of exposed rows.


### U.2. Transfer without assuming GRH

**[PROVED]** In the intermediate counts on $[T]\setminus E$, use the corresponding $T'=T-|E|$ and $m'=T'/n$. These differ from the original values by $O(n^\epsilon)$ and $O(n^{-1+\epsilon})$ respectively. Work on the event that the panel avoids $B$. The same A2 proof with the capped counts applies, including for the twisted tables used in §U.3. We detail the parameters because the order in which the exceptions are chosen matters.

* First fix the required exponents for the result, the number of cells in all tests, $c<c'$, and the cap. Fix the needed internal precision in A2, including the coefficient cost. Fix the irregular exponent in A1 large enough for clipping and the first mismatch in (G8).
* Next choose the fixed difference order $b$ and then $\nu$. Choose $C_2$ in (A4) for that precision. Last choose $\nu'$ for the exceptional row count. The cost of the restored comparisons in A2 does not require the irregular exponent to grow with $C_2$. In each retained comparison condition on the required exposed types. In (A3) at most $b$ unfrozen indices have restricted choice sets, with loss $\exp(O(bu_0))=\exp(o(h))$. All the other indices were frozen first. The absolute coefficient mass in (A4) is also $\exp(o(h))$.
* Replace the raw version of A2 in the direction estimate by its clipped version, using a fixed number $b_0 r$ of cells, with clipping failure smaller than $n^{-H-2}$ and a common cap. For the concentration of their sum apply Markov on the no-clipping event and add the failure probability. Choose $b_0$ first using the absolute constant in (A6). The comparison masses are polynomial for the fixed-depth case. The A3 calculation likewise uses clipped counts inside the Taylor polynomial and adds the clipping probability for the bounded exponential. This requires only a fixed power saving because $K$ is fixed.
* The exposed-type error $O(e^{-\nu'D_h/2})$ replaces the GRH error. Its product with any fixed power of $h$ and the coefficient mass $\exp(O(L^2))$ is still $e^{-\Omega(D_h)}$. In A3 it multiplies the common leading exponential, and it contributes $o(1)$ to the logarithm of the centered moment generating function in (A6). In Theorem L take the comparison mean-square error of the empirical polynomial about $\alpha'=ne^{-m'}$ to be $O(e^{-\Omega(D_h)})$ instead of $O(n^{-\rho_1})$. Indeed the first and disjoint second moments have that accuracy by the same product calculation. On the repeated-label diagonal the factor $q/n$ absorbs the bound $n^{o(1)}$. Thus the conditional first absolute load error is $O(e^{-\Omega(D_h)})$, including the bound (L4) on the true exterior.

For $\log Y>h^5$ an easier argument suffices. All the products required on at most $O(h)$ tested columns, including one extra twisting column, have log conductor $O(h^2)=o(\sqrt{\log Y})$. Apply the classical zero-free region to height $\exp(\sqrt{\log Y})$. Apart from at most one primitive real character by Landau–Page, these products have normalized prime sum $O(\exp(-c\sqrt{\log Y}))$ by the explicit formula as above. If the exceptional character occurs among these products put its support in $E$. Each nonempty product of remaining columns, with or without the single twist as prescribed, still involves a remaining prime and is therefore nonexceptional. The row-set exception is unnecessary. The atom estimate has arbitrary power precision even after multiplying by $2^{O(h)}$, and the exact slot formula can be truncated at zero exposed slots. This proves the required comparisons throughout this range.

### U.3. Restoring the original count

**[PROVED]** Use $U^g$ for the count using contributions from $[T]\setminus E$ on the very same panel. It is an upper bound on $U$. A difference requires some position $e\in E$ whose label occurs nowhere outside $E$. This is precisely an absent all-plus word on the relative table with entries $(\ell_i/p)(\ell_e/p)$ for $i\notin E$. The preceding proof of (G2) at order one applies uniformly to each such relative table whenever (G1) holds. Consequently, conditional on avoiding $B$,
$$
  \Pr(U^g\ne U)\ll |E|/n=o(1),\qquad
  \mathbb E(U^g-U)\ll |E|/n .                                   \tag{U2}
$$
This charge uses the original location and every sign of the exceptional column.

**[PROVED]** To restore factorial moments through order $r$, charge each lost ordered $u$-tuple to one of its at most $u$ entries that was filled, then to an exceptional position filling it. For each fixed exceptional $e$ translate the labels by its word, taking the filled entry to the all-plus label $+$. The other $u-1$ missing entries on the translated table are different from $+$. Thus, writing $\mathcal M_e^g$ for that table's missing set,
$$
 0\le (U^g)_u-(U)_u
 \le u\sum_{e\in E}
       \mathbf1_{\{+\in\mathcal M_e^g\}}
         (|\mathcal M_e^g\setminus\{+\}|)_{u-1}.
$$
By the uniform result (G2) on each relative table, the conditional expectation of the right side is at most $u|E|(n-1)_{u-1} O(n^{-u})=O_u(|E|/n)$. This requires only order $u$. It proves part 2 on conditioning solely on the panel avoiding $B$. For the unconditioned moments at the stronger stated margin choose $\epsilon$ so small that $n^r h|B|/P=o(1)$ and use $U\le n$. For the unconditioned tightness assertion use the conditional first moment and the probability of hitting $B$.

**[PROVED]** For load comparisons on a fixed projected cell, the expected unscaled weight $(1-1/q)^{X_y}$ on the good relative table is $O(1/n)$ at (L1) by the first moment part of Theorem L, and at fixed $q\ge2$ under (P1) by (G3)–(G10) with one target. Adding one exceptional position decreases the load by at most that unscaled weight in its label, which is the all-plus label after the relative translation. Summing these bounds shows an expected loss $O(|E|/n)$ conditional on avoiding $B$. Thus the bounded and probability versions transfer. At $j+1$ the positive starting correction is bounded by the absolute difference of the two loads plus the short-parent weight. Adding exceptional positions can only decrease that weight, as it is a decreasing function of the count including the cutoff. The deterministic bound $s^{q-l}$ on the omitted short products proves the asserted version of (L6).

For $A(\mathcal C)$, first take the actual conditional next-prime average over unused primes outside $B$ on a core avoiding $B$. On good positions (P3) still applies under the conditional law and gives convergence to $\lambda$ in probability. Equation (U2) and Markov bound the effect of restoring the exceptional positions in this average. The average over unused primes in $B$ itself requires additional care because the number of holes can be $n$. We give the bound below.

**[PROVED]** Each fixed $p\in B$ defines two sign classes of the actual column positions. Without a lower estimate on both class sizes the contribution to $A$ could be of order $n|B|/P$. Accordingly the assertion about the unconditioned pool average uses $n|B|/P=o(1)$, which holds under (P1) since $2(\log 2)^2>\log 2$ and $\epsilon$ may be decreased at the outset. The probability of a core meeting $B$ tends to zero as well. Finally $F_1$ on good positions tends to $e^{-(1-s)\lambda}$ by the diagonal argument of Theorem P. Restoring positions only decreases the sum of squared predicted weights, and the total load has the same limit. This proves part 4.

For $\log Y/h\to\infty$ all fixed moment orders are available. For each desired order one may use the construction at that order and choose $\epsilon$ to absorb $n^r h|B|/P$. Thus the original factorial moments of every fixed order converge. This proves part 1 by the moment argument in Theorem G. It covers $\log Y\asymp h\log h$.

## W. The last-prime window and a bound on the distributional error

**[PROVED] Theorem W.** Set $Z_h=T_*/n-\log n$. If
$$
          \liminf_{h\to\infty}\frac{\log Y}h>2(\log 2)^2
                  =0.9609060278\ldots ,
$$
then, **without GRH**, $Z_h$ is tight and every subsequential limit has a density bounded almost everywhere by $e^{-x}$. For every fixed $x$, writing $\lambda=e^{-x}$,
$$
 \max(0,1-\lambda)
 \le\liminf\Pr(Z_h\le x)\le\limsup\Pr(Z_h\le x)
 \le\frac{1}{1+\lambda}.                                        \tag{W1}
$$
In particular $T_*/(n\log n)\to1$ in probability. No sequence of intervals of lengths $o(n)$ captures probability bounded away from zero for $T_*$. This determines the order of the completion window, while allowing different possible continuous limiting profiles.

**[PROVED] Proof.** On the high-probability event of Theorem U with $r=2$, the first and second ordinary moments tend to $\lambda$ and $\lambda+\lambda^2$. Apply Markov and $\Pr(U>0)\ge(\mathbb EU)^2/\mathbb EU^2$ to this conditional law, then add the vanishing exceptional probability. Since $\{Z_h\le x\}=\{U(T)=0\}$ this proves (W1), and letting $x\to\pm\infty$ gives tightness. At the present strict margin the unconditioned first moment also converges, by part 2 of Theorem U at order one. For fixed $u<v$ the original list is increasing and the missing count is decreasing. Therefore
$$
 \Pr(u<Z_h\le v)\le\mathbb E[U(T(u))-U(T(v))]
                     \longrightarrow e^{-u}-e^{-v}              \tag{W2}
$$
where the arrow concerns the right-hand side. On intervals with endpoints of continuity of a weak limit, the limiting interval probability is at most the integral of $e^{-x}$. Enlarge intervals using continuity endpoints and then let the enlargement shrink. This excludes atoms and proves the density assertion. If intervals of length $o(n)$ had uniformly positive probability on a subsequence, tightness would allow passage to a further subsequence with convergent normalized centers and a weak limit. The limit would charge the limiting center, a contradiction.

**[PROVED] Rate comparison without GRH.** Under the same hypothesis the comparison in part 4 of Theorem U strengthens to
$$
      \mathbb E|A-\lambda|+\mathbb E|\Lambda_k-\lambda|
           \longrightarrow0\quad\text{for each fixed }k\ge1.      \tag{W3}
$$
Indeed $A\ge0$ and $\mathbb EA=\mathbb EU\to\lambda$. For $\Lambda_k$ use the conditional comparison, (U2)'s load restoration argument and the exceptional cost $nh|B|/P=o(1)$. For a nonnegative random variable $V$ converging in probability to $\lambda$ with converging means, $\mathbb E|V-\lambda|=\mathbb EV+\lambda-2\mathbb E\min(V,\lambda)\to0$. Thus $\mathbb E|A-\Lambda_1|\to0$ and $\mathbb E|\Delta_2|\to0$.

**[PROVED] Theorem W2.** Suppose $\liminf\log Y/h>r(\log 2)^2$ for a fixed positive integer $r$. The original unconditioned law satisfies
$$
 \begin{split}
 \limsup d_{\rm TV}(\mathcal L(U),\operatorname{Pois}(\lambda))
        &\le \min(1,(2\lambda)^r/r!),\\
 \limsup|\Pr(Z_h\le x)-e^{-\lambda}|
        &\le\min(1,\lambda^r/r!),\\
 \limsup\sup_{x\in\mathbb R}
        |\Pr(Z_h\le x)-e^{-e^{-x}}|
        &\le e^{-r/4}+(e/4)^r .                                  \tag{W4}
 \end{split}
$$
At each fixed $r$ the statement allows a positive error.

**[PROVED] Proof.** Condition as in Theorem U. To bound the mass at $0\le i<r$, bracket the indicator of exactly $i$ occurrences by the two consecutive alternating sums of $\binom{U}{i}\binom{U-i}j$ through $j=r-i-1,r-i$, interpreted as zero if $U<i$. The width in expectation tends to $\lambda^r/(i!(r-i)!)$. This follows also from $\sum_{j=0}^d(-1)^j\binom lj=(-1)^d\binom{l-1}d$ for $l\ge1$. The Poisson mass obeys the same bracket. Each tail beyond $r-1$ is at most its order-$r$ binomial moment. Sum the positive differences for the first bound, use $i=0$ alone for the second and remove the conditioning at cost $o(1)$. For $\lambda\le r/4$, use $r!\ge(r/e)^r$ and the monotonicity of the distribution functions to upgrade the pointwise bound to a uniform one by a finite grid in the continuous Gumbel distribution, including its limit at $+\infty$. For $\lambda>r/4$, monotonicity bounds both distribution functions by $e^{-r/4}+(e/4)^r+o(1)$. This proves (W4).

**[OPEN] Sharpness for the limiting law.** Neither (W1) nor (W4) identifies the limit for any fixed finite value of $\liminf\log Y/h$. Taking $r\to\infty$ at fixed finite ratio would invalidate the hypothesis. The pointwise approximation threshold in §C and the sufficient thresholds in §§G and L are different mathematical statements.

## C. The scalar approximation scale

**[PROVED] Theorem C.** The scaling at $k=j+1$ is $q=2^{j+1}\in[2h,4h)$, hence $m/q$ stays between $\log 2/4+o(1)$ and $\log 2/2+o(1)$. At $k=\lceil\frac12\log_2 h\rceil+O(1)$ it is $\Theta(\sqrt h)$. Thus the second range is a growing tilt. Even in the first range the following sharp degree distinction holds for the **pointwise scalar majorant against its fair reference**.

Take $S=qm+O(1)$ integral, $z=(2J-S)/q$ and
$$
     f(z)=a_0\cosh(\theta z),\qquad
     a_0=(1-(q-1)^{-2})^{S/2},\qquad
     \theta=q\,\operatorname{atanh}(1/(q-1)).
$$
The exact split ratio $1+D_y/w_y$ equals $f(z)$, and its fair expectation at $J\sim\operatorname{Bin}(S,1/2)$ is one. Fix any constant $\beta>0$ and allow the floor $J,S-J\ge \beta(q/2)\log h$. For fixed $0<\epsilon<1$ the following hold.

* For any polynomial $P$ of degree at most $(2-\epsilon)m/\log m$ that majorizes $f$ on the allowed lattice,
$$
        \mathbb E_{\rm fair}|P(z)|\ge
             \exp((\epsilon/2+o(1))m).                          \tag{C1}
$$
This remains true with the expectation restricted to the allowed lattice.
* There exists a nonnegative majorant of even degree $d=(2+\epsilon+o(1))m/\log m$ valid on the whole lattice with
$$
        0\le \mathbb E_{\rm fair}(P(z)-f(z))
                \le \exp((-\epsilon/2+o(1))m).                  \tag{C2}
$$

**[PROVED] Proof.** Let $d$ be the integer part of the lower degree threshold in the first assertion. Choose $d+1$ equally spaced lattice nodes centered to within one lattice step at zero, with spacing $\Delta\asymp d^{-1/2}$ obtained by rounding to a multiple of $2/q$. All have $|z|\le C\sqrt d$ and obey the floor. Stirling's formula gives individual probabilities at least $q^{-1}e^{-O(d)}$, since $S\asymp q^2$ and the squared distance of each $J$ from $S/2$ divided by $S$ is $O(d)$. At the allowable endpoint $z_*=(S-2\lceil\beta(q/2)\log h\rceil)/q$ one has $\log f(z_*)=m-O(\log h)$ using $\theta=1+O(1/q)$ and $\log a_0=O(1)$. The Lagrange coefficient at node $i$ has modulus at most $(C m/\Delta)^d/(i!(d-i)!)$. Their sum is at most $(C' m/\sqrt d)^d$. Bounding each nodal value by its absolute expectation divided by the node probability therefore gives
$$
   e^{m-O(\log h)}\le q e^{O(d)}
           (C'm/\sqrt d)^d\,\mathbb E_{\rm fair}|P(z)|.
$$
Taking logarithms proves (C1). For (C2) let $M=S/q$ and use the even Taylor terms of $f$ through degree $d-2$, plus $f(M)(z/M)^d$. Every omitted term has a nonnegative coefficient and is bounded on $|z|\le M$ by its value at $M$ times $(|z|/M)^d$. Also $\mathbb E_{\rm fair}|z|^d\le (Cd)^{d/2}$ by the sign-sum moment generating function $(\cosh(u/q))^S\le\exp(Su^2/(2q^2))$. Thus the extra term costs at most $e^{m+O(1)}(Cd/M^2)^{d/2}$, proving (C2).

**[PROVED] Scope.** This is a degree threshold for an individual scalar test with pointwise domination. A lower bound on $J$ alone does not turn that degree into $O(\log h)$. The conclusion says nothing about necessity of a particular growth rate of $Y$ for the original signed expectation. The relative estimates of §S retain averaging over actual rows and cells.

## S. Scalar localization of the starting correction

**[PROVED under (D)] Theorem S.** Let $h=Y^{a+o(1)}$, $0<a<1/2$, $n=2^h$, $T=\lfloor n(\log n+x)\rfloor$, $m=T/n$, $\lambda=e^{-x}$ and $L=\log h$. Use the unchanged prime table and the uniform ordered injection of distinct rows. Set $j=\lceil\log_2 h\rceil$, $Q=2^j$, $q=2Q$. At the split $k=j+1$ denote the parent sizes by $S_y$, the plus counts on the new prime by $J_y$ and the scalar character sums by $\Sigma_y=2J_y-S_y$. Put
$$
 B_y=Q\left[(1-1/Q)^{J_y}+(1-1/Q)^{S_y-J_y}\right],
 \qquad w_y=q(1-1/q)^{S_y}.
$$
Thus $\Lambda_j=\sum_y B_y$, $\Lambda_{j+1}=\sum_y w_y$, and $V_h=(\sum_{S_y>l}(B_y-w_y))_+$ for $l=o(L)$. Fix $0<\varepsilon<1$ and define
$$
 A_h=(1-\varepsilon)\log L,\qquad
 C_h=\sum_y B_y\,\mathbf1_{\{|\Sigma_y|>Q A_h\}} .
 \tag{S1}
$$
Then for each fixed $t>0$,
$$
 \frac{|\Lambda_j-\lambda-C_h|+|V_h-C_h|}{1+\Lambda_j}
       \longrightarrow 0\quad\text{in }L^1,
 \qquad
 \mathbb E|e^{-t V_h}-e^{-t C_h}|\longrightarrow0 .             \tag{S2}
$$
Consequently the bounded correction in equation (29) of *Prism Antipodal Load* vanishes if and only if $C_h\to0$ in probability. The following hyperbolic cosine representation is exact.
$$
 B_y=w_y (1-(q-1)^{-2})^{S_y/2}
      \cosh\left(\Sigma_y\operatorname{atanh}(1/(q-1))\right).
 \tag{S3}
$$
Indeed $(1-2/q)^{1/2}/(1-1/q)=\sqrt{1-(q-1)^{-2}}$ and $-\tfrac12\log(1-2/q)=\operatorname{atanh}(1/(q-1))$. In terms of the parent normalization $|\Sigma_y|/q$, the cutoff in (S1) is $A_h/2$.

### A shrinking spectral window

**[PROVED under (D)] Lemma S1.** On the finer cube after retaining $d=h-j$ rows let $N=2^d$, $X_z$ be the count in label $z$, $\mu=Qm$ and $Z_z=(X_z-\mu)/\sqrt\mu$. Use uniform cube measure for inner products and norms. Write $P_1$ for averaging over a single uniform coordinate flip. For every fixed $B>0$ some constant $K=K(a,B)$ has the following property outside a set of panel probability $O(n^{-B})$. For every $R>0$ and every function $u$ supported on $|Z|\ge R$,
$$
 |\langle u,P_1u\rangle|
   \le\left(K/\sqrt L+2/R^2\right)\|u\|_2^2 .                   \tag{S4}
$$
The support and values may be selected after observing the counts.

**[PROVED under (D)] Proof.** We use the slot coefficient estimate, the column prime estimate and the independent matrix moment inequality (6) from §2 of *Prism Antipodal Load*. We give the changes required when the spectral window shrinks. Let $V$ consist of the Euclidean-orthonormal sign monomials of degrees $s$ with $|1-2s/d|\ge K/\sqrt L$. Its rank $r_0$ satisfies $r_0/N\le 2\exp(-dK^2/(2L))\le n^{-\delta}$ for $\delta=c/L$ with $c=K^2/(4\log 2)$ eventually. Its row norms squared are all $r_0/N$.

Put $\delta_0=1/(2a)-1$. Choose $\nu,\eta>0$ small enough that
$$
 4\eta\log 2+\nu<\delta_0,\qquad 1+4\eta\log 2+2\nu<1/a,
 \qquad 2\eta<\nu/(8\log 2).
$$
Take $r=\lfloor\eta L\rfloor$ and let $K$ be large enough that $c\eta/4>B+5$. The nonnegative trace
$$
 F=\operatorname{tr}\left[\left(V^\top\operatorname{diag}(Z_z^2-1)V\right)^{2r}\right]
$$
has degree $4r$ in the normalized counts $X_z/\mu$, with absolute coefficient sum at most $N^{2r}(4\mu+1)^{2r}\le n^{2r+o(1)}$ by cyclic expansion. At up to $4r$ prescribed column positions the one-slot relative sign-atom error is at most $h^{-\nu}$. By the exact falling-factorial coefficient bound of that §2 the centered contribution of any $u$ active slots is at most $(e^2 h^{-\nu})^u$. Truncate the slot expansion at $u_0=\lfloor h/8\rfloor$. Its omitted normalized error is at most
$$
 \sum_{u>u_0}\binom du(e^2h^{-\nu})^u
 \le n^{-(\nu/(8\log2)+o(1))L}.
$$
Partitioning coincident positions costs $\exp(O(L\log L))=n^{o(1)}$, since $\mu\ge1$. Thus the total transfer error on $F$ is $n^{-\Omega(L)}$. In the retained signed functional (5) there are at most $3^h$ terms counted with multiplicity. This exponential cost is included below.

Fix the genuine primes in a retained comparison term with $E\le 2^{u_0}\le n^{1/8}$ exposed types. The prime estimate on the unchanged columns gives uniform type sizes
$$
 B_a=(T/E)(1+O(n^{-3/8+o(1)})).
$$
Indeed the normalized error on a sign type is $O(n^{-1/2+o(1)})$ in absolute terms before multiplying by $E$ for relative error. Products of exposed row primes with the fixed progression twists have log modulus $O(h\log h)$. Each type in the polynomial calculation allocates $B_a$ positions to $N/E$ equally likely cells. No prime row has been resampled with replacement.

For this comparison only, take one independent uniform label stream per type. Bracket $B_a$ by two Poisson lengths with respective means $(1\pm n^{-1/4})B_a$, independent across types and of the streams. The probability of any failed bracket is at most $2E\exp(-\Omega(n^{3/8}))$ by the exponential moment bound for Poisson variables, since $B_a\gg n^{7/8}$. For each endpoint separately the cell counts are independent Poisson variables with means $\mu(1+O(n^{-1/4}))$. The two endpoints need not be independent.

Write $Z^2=(Z_+)^2+((-Z)_+)^2$. The parts are monotone in opposite directions, so on successful bracketing the compressed matrices for each part are sandwiched in positive semidefinite order between the corresponding endpoint matrices. The expectation of each endpoint part differs uniformly from its value in expectation at reference mean $\mu$ by $n^{-1/8+o(1)}$. To see this, couple each Poisson count to one of mean $\mu$ by adding an independent Poisson difference to the smaller mean. The standardized difference has second moment $O(n^{-1/4+o(1)})$ since $\mu=O(h^2)$, and both standardized counts have bounded second moments. Apply Cauchy–Schwarz to $|x_+^2-y_+^2|\le |x-y|(|x|+|y|)$. The two reference expectations sum to one.

Clip each endpoint part at $h^{12}$ for concentration. The probability of any clipping and the resulting change in its mean are $\exp(-\Omega(h^6))$, using the standardized exponential moments at $\pm1$ and the fourth moments. For each of the four arrays, whose entries are independent within that array, apply (6) of *Prism Antipodal Load* at moment parameter $b=\lfloor n^{\delta/4}\rfloor$ and operator threshold $n^{-\delta/8}$. The upper bound on the failure probability is
$$
 r_0\left(C b h^{24}\,(r_0/N)n^{\delta/4}\right)^b
 \le \exp(-\Omega(n^{\delta/4}\delta\log n)).
$$
Here $\delta\log n\gg\log h$, so the polynomial factor and $r_0$ are absorbed. This high moment is confined to the independent comparison arrays. The sandwich gives centered compressed norm $O(n^{-\delta/8})$ for the original multinomial comparison. On any failure the multinomial raw counts are at most $T$, so even a trace cost $n^{O(L)}$ times the combined failure probability is negligible. Each comparison expectation of $F$ is therefore at most $n^{1-c\eta/4+o(1)}$ plus a negligible error. After the $3^h$ factor and the transfer error, Markov gives
$$
 \left\|V^\top\operatorname{diag}(Z_z^2)V\right\|_{\rm op}\le2
$$
except with probability $O(n^{-B})$. The restriction of each vector in the column space of $V$ to $|Z|\ge R$ has squared norm at most $2/R^2$ times its total squared norm. Duality gives the same bound on the projection of $u$ into that space. On its orthogonal complement the single-flip eigenvalues have magnitude at most $K/\sqrt L$. This proves (S4).

### Isolating the exceptional scalar sum

**[PROVED under (D)] Proof of Theorem S.** Let $v=m/Q$, $f_z^2=n(1-1/Q)^{X_z}$ with $f_z\ge0$, so $\mathbb E_z f_z^2=\Lambda_j$. The ratio $v$ remains in a fixed compact subset of $(0,\infty)$ and $v\le\log 2+o(1)$. By Lemma 1 of *Prism Antipodal Load* applied to the constants, for some $\eta_1>0$, with probability tending to one
$$
 \mathbb E_z Z_z^{2r}\le(C_1r)^r
       \quad(1\le r\le p=\lfloor\eta_1 L\rfloor).
$$
Take $T_0=\kappa L\log L$ where $0<\kappa<\eta_1/\sqrt{\log 2}$. The weights $f_z^2\mathbf1_{\{Z_z\ge-T_0\}}$ are uniformly integrable under cube averaging on these good panels. For $u=-Z_z\ge0$ one has $f_z^2\le ne^{-m}\exp(\sqrt v\,u)$. Choose $D_0$ large with $C_1/D_0^2<1/2$. For large $w\le D_0\sqrt p$, Markov at $r=\lfloor w^2/(2D_0^2)\rfloor$ gives $\Pr_z(u\ge w)\le e^{-c_0 w^2}$ for a fixed $c_0>0$. Summing over unit intervals bounds the weighted tail above any large fixed $w$ through $D_0\sqrt p$. Between $D_0\sqrt p$ and $T_0$ use the bound
$$
 ne^{-m}\sup_{D_0\sqrt p\le w\le T_0} e^{\sqrt v\,w}(C_1p/w^2)^p .
$$
The logarithm is convex in $w$, so the maximum is at an endpoint. Its lower-end value tends to zero by the choice of $D_0$, and the upper-end logarithm is at most $(\kappa\sqrt{\log 2}-\eta_1+o(1))L\log L$. This proves the claimed integrability.

Use the empirical normal limit from §6 of *Prism Antipodal Load*. On compact sets along a subsequence $v\to v_0$, the weight converges to $\lambda e^{-\sqrt{v_0} Z-v_0/2}$, whose Gaussian mean is $\lambda$. Thus
$$
 \mathbb E_z f_z^2\mathbf1_{\{Z_z\ge -T_0\}}=\lambda+o_{\Pr}(1).
 \tag{S5}
$$
This holds along the whole sequence by compactness. For any direction $i$ the cube fraction with $|X_z-X_{z^i}|>Q A_h$ is $O(A_h^{-2})$ by the empirical second moment and $\mu/Q^2=v$. Uniform integrability shows that removing those endpoints in (S5) changes it by $o_{\Pr}(1)$, uniformly in $i$.

On $Z_z<-T_0$, if $|X_z-X_{z^i}|\le Q A_h$ then also $Z_{z^i}<-T_0/2$ for all large $h$. On these pairs,
$$
 f_z^2\le (1-1/Q)^{-Q A_h/2} f_z f_{z^i}
       \le L^{(1-\varepsilon)/2+o(1)} f_z f_{z^i}.
$$
With $u_z=f_z\mathbf1_{\{Z_z<-T_0/2\}}$, the directional average of this restricted weighted mass is bounded by $L^{(1-\varepsilon)/2+o(1)}\langle u,P_1u\rangle$. Equation (S4) makes it at most $L^{-\varepsilon/2+o(1)}\Lambda_j$. By conditional Markov and slot exchangeability the same mass for the designated split divided by $1+\Lambda_j$ tends to zero in probability. The endpoints with $|X_z-X_{z^i}|>Q A_h$ contribute precisely $C_h$ for that split, since each pair is counted in both orientations. Hence $|\Lambda_j-\lambda-C_h|/(1+\Lambda_j)=o_{\Pr}(1)$.

Finally (14) and (17) of *Prism Antipodal Load* imply $|V_h-(\Lambda_j-\lambda)_+|/(1+\Lambda_j)=o_{\Pr}(1)$ as in its Theorem 8. The positive part is a contraction and $C_h\ge0$. Both normalized terms in (S2) are bounded since $0\le C_h,V_h\le\Lambda_j$. For the exponential comparison, on bounded $\Lambda_j$ use Lipschitz continuity. For $\Lambda_j$ larger than a fixed sufficiently large $M$, both arguments exceed $M/2$ except on an event of probability tending to zero, by the two relative estimates. Let $M\to\infty$ and use boundedness. This proves (S2).

**[OPEN]** The positive tail in (S1) can still carry mass through large values of $|\Sigma_y|/Q$. The reduction does not bound that tail by $o_{\Pr}(1)$. At $k=\lceil\tfrac12\log_2 h\rceil+O(1)$ one has $m/2^k=\Theta(\sqrt h)$, so the bounded-$v$ integrability argument does not apply there.

### A lower starting depth via simultaneous coordinate flips

**[PROVED under (D)] Theorem S2.** There are constants $K_0>0$, $D_0>0$ and $\kappa_0>0$ depending only on the fixed parameters such that the following holds. Define
$$
 k_* = \left\lceil\log_2\frac{m}{\kappa_0 L}\right\rceil
       =\log_2 h-\log_2\log h+O(1),\qquad
 Q_*=2^{k_*},\qquad v_* = m/Q_*,\qquad r_*=\lceil D_0 L\rceil .
$$
Here $\kappa_0 L/2<v_*\le\kappa_0 L$. Retain the first $d_*=h-k_*$ coordinates and let $F$ be any predetermined subset of $r_*$ of them. Write $X_z$ for the counts at this new depth, $f_z^2=n(1-1/Q_*)^{X_z}$ and $z^F$ for the point obtained by flipping every bit of $F$. Put
$$
 A_*= K_0\sqrt{v_* L}/4,\qquad
 W_F=\mathbb E_z f_z^2
       \mathbf1_{\{|X_z-X_{z^F}|>Q_* A_*\}} .                   \tag{S6}
$$
This is a scalar difference across two antipodal cells, involving $r_*$ genuine coordinates. It does not assert that these two cells are the children of a single new prime. Then
$$
   \mathbb E\frac{|\Lambda_{k_*}-\lambda-W_F|}{1+\Lambda_{k_*}}
       \longrightarrow0.                                      \tag{S7}
$$
In particular, for each fixed $0<s<1$, $t=1-s$ and the residuals $R_k(s)$ of (22) in *Prism Antipodal Load*, using any common cutoff $l=o(L)$, one has
$$
 \mathbb E s^U-e^{-t\lambda}=
       \sum_{k=1}^{k_*}\mathbb E R_k(s)
       -e^{-t\lambda}\mathbb E(1-e^{-tW_F})+o(1).                \tag{S8}
$$

**[PROVED under (D)] Proof of the central mass estimate.** At this depth put $\mu=Q_*m$, $Z_z=(X_z-\mu)/\sqrt\mu$, $\alpha=ne^{-m}$, $R=K_0\sqrt L$ and $\mathcal T=\{z:Z_z<-R\}$. Choose $p=\lfloor\eta_2 L\rfloor$ with $\eta_2>0$ small enough for Lemma 1 of *Prism Antipodal Load* both on the constants and on the sign monomials with $|1-2i/d_*|\ge1/2$ at degree $i$. Require also the raw polynomial transfer (5) there for degrees through $2p$. This uses only $2\eta_2\log 2<\delta_0$ and sufficient slack for the slot estimate, available by reducing $\eta_2$. With probability tending to one
$$
 \mathbb E_z Z_z^{2p}\le(C_1 p)^p,\qquad
 \|V^\top\operatorname{diag}(Z_z^{2p})V\|_{\rm op}\le(C_1p)^p
$$
for the latter orthonormal columns $V$. Increase $C_1$ to include the same scalar moment bound for an independent Poisson variable of mean $\mu$ in standardized units. This bound follows from the moment generating function at $\pm\sqrt p$ as in §2 of that manuscript. Choose $K_0$ so large that
$$
 (64 C_1p/R^2)^p\le h^{-10}
$$
eventually. Choose $D_0$ with $D_0\log(10/7)>4$. Finally choose $0<\kappa_0<1$ so small that $2K_0\sqrt{\kappa_0}<\min(1/2,\eta_2/20)$. These choices also give $A_*\le L$.

Let $b=1-1/Q_*$, $d_1=-\sqrt\mu\log b\le 2\sqrt{v_*}$ and $\gamma=n b^\mu\le\alpha$. On $|Z|\le R$ approximate $f^2=\gamma e^{-d_1Z}$ by
$$
 P(Z)=\gamma\sum_{a=0}^p\frac{(-d_1 Z)^a}{a!}.
$$
The absolute error is at most $\gamma e^{d_1 R}(e d_1R/(p+1))^{p+1}=o(1)$ by the choice of $\kappa_0$. Outside this region $|P(Z)|\le\gamma e^{d_1 R}(|Z|/R)^{2p}$, so its average absolute contribution is $o(1)$ for both the empirical counts on the stated good event and the Poisson calculation. The actual upper tail $Z>R$ costs $o(1)$ since $f^2\le\alpha$ there. In the Poisson calculation $\mathbb E f^2=\alpha$ and $\mathbb E f^4=\alpha^2 e^{v_*}$. Thus even the Poisson lower tail costs $o(1)$ by Cauchy and $\Pr(|Z|>R)\le h^{-10}$.

For clarity, $\mathbb E_z P(Z_z)$ differs by $o_{\Pr}(1)$ from the Poisson mean of $P$. Indeed apply (5) of *Prism Antipodal Load* to the first and second powers of this average. The absolute coefficient cost in the normalized counts is $\exp(O(L^2))=n^{o(1)}$, as $d_1\sqrt\mu=O(h)$. In each retained comparison term each label has probability at most $n^{-1+o(1)}$ per position, and total intensity $\mu(1+O(n^{-1/2+o(1)}))$ uniformly. For distinct labels the joint standardized moment generating function on $|z_1|=|z_2|=1$ differs by $O(n^{-1/2+o(1)})$ from the independent standardized Poisson product. In fact before centering each position contributes $1+\sum_{i=1}^2 p_i(e^{z_i/\sqrt\mu}-1)$, where $p_i$ are its label probabilities. The log expansion has quadratic and higher error $O(n^{-1+o(1)})$ after summing, and the linear intensity error is $O(n^{-1/2+o(1)})$. The centered Poisson factors are bounded on those circles. The identical argument with one variable covers the marginal and the repeated-label terms. Cauchy extraction up to degree $2p$ and the coefficients of $P$ cost $n^{o(1)}$. Equal-label terms in the second moment occupy fraction $Q_*/n=n^{-1+o(1)}$ and have size $n^{o(1)}$. The short-slot signed coefficients sum to one and have absolute sum $n^{o(1)}$ here, using the original cutoff $O(h/L)$ for this fixed-precision transfer. The variance is therefore $o(1)$ and the mean has the stated approximation. We conclude that
$$
            \mathbb E_z f_z^2\mathbf1_{z\notin\mathcal T}
                       =\lambda+o_{\Pr}(1).                    \tag{S9}
$$

**[PROVED under (D)] Proof of (S7).** If $|X_z-X_{z^F}|>Q_* A_*$ then $|Z_z|>R/8$ or $|Z_{z^F}|>R/8$, so the cube fraction is at most $2h^{-10}$ on the good event, for every $F$. On $\mathcal T^c$ one has $f_z^2\le\alpha\exp(\sqrt{v_*}R)\le O_x(h)$. Thus the mass contributed to (S6) by this region is negligible. For $z\in\mathcal T$ and gap at most $Q_* A_*$ the other endpoint has $Z_{z^F}<-R/2$. As before, $f_z^2\le e^{A_*} f_z f_{z^F}$ for all large $h$. Let $u_z=f_z\mathbf1_{\{Z_z<-R/2\}}$. Averaging this restricted mass over $F$ gives the upper bound
$$
 e^{A_*}\langle u,P_{r_*}u\rangle
  \le e^{A_*}\left[(4C_1p/R^2)^p+(7/10)^{r_*}\right]\Lambda_{k_*}
  =o(\Lambda_{k_*}),
$$
by the exact distinct-coordinate flip estimate (7)–(8) of *Prism Antipodal Load* at spectral cutoff $1/2$. The recurrence bound applies since $r_*\le d_*/20$ eventually. Exchangeability and Markov pass the relative estimate to the designated $F$. Equation (S9) now proves (S7) in probability and boundedness gives its mean version.

**[PROVED under (D)] Proof of (S8).** The estimate (28) of *Prism Antipodal Load* makes the product $F_{k_*}$ there equal to $e^{-t\Lambda_{k_*}}+O_s((1+\log Q_*)^2/Q_*)$ uniformly. By (S7) the difference from $e^{-t(\lambda+W_F)}$ tends to zero in mean, by separating bounded and large loads as for (S2). Telescope (23) through $k_*$ using the summed error estimate of Theorem 7 there. This yields (S8).

**[REDUCED]** At each fixed clock $x$ the signed difference on the right of (S8) tending to zero on a dense set of $s\in(0,1)$ is necessary and sufficient for the marginal Poisson law by the generating-function argument in §7 of *Prism Antipodal Load*. Comparison to its (29) and (S2) gives the more explicit upper-layer identity
$$
  \sum_{k=k_*+1}^{j}\mathbb E R_k(s)
  =e^{-t\lambda}\,\mathbb E\left[e^{-t W_F}-e^{-t C_h}\right]+o(1).
  \tag{S10}
$$
In particular the sum on this range vanishes if and only if the two displayed Laplace averages agree asymptotically. The individual bounded correction at the new starting depth vanishes if and only if $W_F\to0$ in probability.

**[OPEN]** Equation (S10) moves the starting comparison past $\log_2\log h+O(1)$ layers. It does not prove that the two Laplace averages coincide, that either tail vanishes, or that the remaining signed terms have the required sum. Section S3 below treats the lower depth with a different normalization.

### S. Scalar localization below the central scale, down to one retained test

**[PROVED under (D)] Theorem S3.** Suppose $1\le k\le j$ with $v=m/Q\to\infty$ and $Q=2^k$. This includes $k=\lceil\tfrac12\log_2 h\rceil+O(1)$ and $k=1$. At the genuine split from $k+1$ to $k$, use $S_y,J_y,\Sigma_y$ as in (S1) with this new $Q$. Write
$$
 A=\min\{\tfrac14\log L,\tfrac12\log v\},\qquad
 \mathcal B=\{y:|\Sigma_y|>QA\},
 \qquad W_k=\sum_{y\in\mathcal B}Q\left[(1-1/Q)^{J_y}
                           +(1-1/Q)^{S_y-J_y}\right].
$$
Then
$$
 \mathbb E\frac{\Lambda_k-W_k}{1+\Lambda_k}
     \ll_x e^{-v/4}+L^{-1/4}+v^{-1/2}+O(n^{-1}).               \tag{S11}
$$
This localization captures the entire leading load, whereas (S2) and (S7) isolate an excess above $\lambda$.

**[PROVED under (D)] Proof.** On the finer cube of dimension $h-k$ use $\mu=Qm$, $Z_z=(X_z-\mu)/\sqrt\mu$, $f_z^2=n(1-1/Q)^{X_z}$. Lemma S1 works uniformly through $1\le k\le j$ because $\mu=O(h^2)$, $N=n/Q=n^{1+o(1)}$ and the transfer parameters and bracketing estimates are unchanged. Since $1+1/(2Q)\le -Q\log(1-1/Q)\le2$, one has $f_z^2\le ne^{-m} e^{-v/4}$ on $Z_z\ge-\sqrt v/8$. On the complementary set, if $|X_z-X_{z^i}|\le Q A$ then $Z_{z^i}<-\sqrt v/16$ eventually, because $A/v\to0$. Also $f_z^2\le e^A f_zf_{z^i}$ on these pairs. Apply (S4) to $u_z=f_z\mathbf1_{\{Z_z<-\sqrt v/16\}}$ and divide by $1+\Lambda_k$. This bounds the directional average of the remaining small-gap contribution by $e^A(K/\sqrt L+512/v)$. The normalized contribution is at most one on the exceptional set. Exchangeability passes its expectation to the designated prime, proving (S11).

**[PROVED under (D)]** At fixed $0<s<1$, put $t=1-s$ and let $H_Q$ be the finite allocation kernel of Theorem 6 in *Prism Antipodal Load*. Define
$$
 G_k(s)=\prod_{y\in\mathcal B} H_Q(J_y)H_Q(S_y-J_y).
$$
Then
$$
 \mathbb E s^U=\sum_{r=1}^k\mathbb E R_r(s)+\mathbb E G_k(s)+o(1).
                                                                    \tag{S12}
$$
Indeed, the product $F_k$ over all cells satisfies
$$
 0\le G_k(s)-F_k\le
      \min\{t(\Lambda_k-W_k),\ e^{-t W_k}\}.
$$
The first bound follows by $1-s^u\le tu$ for each nonnegative integer $u$ in the finite calculation, and the second from the upper sign of (28) of *Prism Antipodal Load* applied to the retained collection. On bounded $\Lambda_k$ use (S11) directly. On $\Lambda_k>M\ge1$, the event $W_k<\Lambda_k/2$ has probability $o(1)$ by (S11), and otherwise the second bound is at most $e^{-t M/2}$. Let $M\to\infty$ and telescope the summed error estimate of Theorem 7 of that manuscript. This proves (S12).

**[REDUCED]** For $k\to\infty$ with $m/2^k\to\infty$, (28) of *Prism Antipodal Load* allows $G_k(s)$ in (S12) to be replaced by $e^{-t W_k}$ with uniform error $O_s((1+\log Q)^2/Q)$. In particular the requested upper sum down to $k_1=\lceil\tfrac12\log_2 h\rceil$ satisfies
$$
 \sum_{r=k_1}^j\mathbb E R_r(s)
   =\mathbb E e^{-tW_{k_1-1}}
      -e^{-t\lambda}\mathbb E e^{-t C_h}+o(1).                 \tag{S13}
$$
At $k=1$ the corresponding one-layer necessary and sufficient comparison for the Poisson law is
$$
 \mathbb E R_1(s)+\mathbb E
     \prod_{y:\,|\Sigma_y|>2A} H_2(J_y)H_2(S_y-J_y)
       \longrightarrow e^{-t\lambda}                            \tag{S14}
$$
for $s$ in a dense subset of $(0,1)$, with $\Sigma_y$ from the penultimate prime. Here $H_2(0)=s^2$ and $H_2(b)=1-t2^{1-b}$ for $b\ge1$. This retains the exact terminal indicator inside $R_1$.

**[OPEN]** Equations (S13) and (S14) do not assert negligibility of the retained scalar tail. At these lower depths it can carry the full leading term. A proof still needs the Laplace comparison in (S13) for upper-layer cancellation, or the marked expectation in (S14) for the complete law.

## B. A bilinear comparison with both designated positions removed

**[PROVED under (D)] Theorem B.** Use the unmodified prime table, $h=Y^{a+o(1)}$, $0<a<1/2$, and write $j=\lceil\log_2 h\rceil$, $t=1-s$ for fixed $0<s<1$, $\lambda=e^{-x}$. The discrepancy in Equation (29) of *Prism Antipodal Load* equals a sum of bilinear correlations with total absolute **kernel** mass $O_{s,x}(h^3\log h)$, up to $o(1)$. Each kernel omits both designated signs. The mass bound is deterministic, including on exceptional cores. In this section (D) enters only in the passage at the top. No estimate for a sum of absolute Walsh coefficients is used.

### B.1. Exact bilinear identities

**[PROVED] Definitions.** At depth $k$ put $q=2^k$ and retain a uniform ordered injection $C$ of $h-k$ primes from the pool $\mathcal P$. Write $M=|\mathcal P|-h+k$. The original positions $[T]$ are partitioned by their retained sign labels into cells $I_y$ of size $S_y$, including zeros. In all actual averages the next row $p$ is uniform among the $M$ unused primes. Set $x_i(p)=(\ell_i/p)$, a Legendre symbol, and for a sign vector $b$ put
$$
 \Sigma_y(b)=\sum_{i\in I_y} b_i,\qquad
 J_y(b)=(S_y+\Sigma_y(b))/2 .
$$
For fixed $s$ let $H_q(S)$ be the generating function of the empty-box count at argument $s$ in the finite calculation distributing $S$ objects independently and uniformly to $q$ boxes. In particular $H_1(S)=s^{\mathbf1_{\{S=0\}}}$. Define
$$
 B_y(b)=H_{q/2}(J_y(b))H_{q/2}(S_y-J_y(b)),\qquad
 \mathcal F_{k,C}(b)=\prod_y B_y(b),\qquad F_k(C)=\prod_y H_q(S_y).
$$
Thus $\mathcal F_{k,C}(x(p))=F_{k-1}(C,p)$, $F_0=s^U$ and $F_h=H_n(T)$. These finite calculations define functions on actual prime panels.

**[PROVED] Lemma B1.** For any $f$ on the sign cube with $f(-b)=f(b)$ define its multilinear evaluation
$$
 L_r f(x)=\sum_{b\in\{\pm1\}^T} f(b)\prod_{i=1}^T\frac{1+r x_i b_i}{2},\qquad 0\le r\le1.
$$
This definition is a polynomial identity. Below it is evaluated using scalar binomial sums. Write $\partial_{iu}f$ for the four-corner difference $(f_{++}-f_{+-}-f_{-+}+f_{--})/4$ at two **distinct** positions $i,u$, and $L_r^{-iu}$ for the evaluation in the remaining positions. Put
$$
 K_{iu}^f(x)=\int_0^1(1-r)L_r^{-iu}\partial_{iu}f(x)\,dr.
$$
Then
$$
 f(x)-L_0 f=\sum_{i\ne u} x_i x_u K_{iu}^f(x).                  \tag{B1}
$$
The sum is ordered. Indeed $L_r f(x)$ is even in $r$ by global sign reversal, so its first derivative at zero vanishes. Its second derivative differentiates two distinct linear factors, giving the ordered sum of $x_i x_u L_r^{-iu}\partial_{iu}f$. Taylor's integral identity proves (B1). In particular $K_{iu}^f$ is a function of $x_{[T]\setminus\{i,u\}}$ alone.

**[PROVED]** Define a finite arithmetic correlation by
$$
 \mathcal B_k(f)=\mathbb E_C\frac1M\sum_{p\notin C}\sum_{i\ne u}
    \left(\frac{\ell_i\ell_u}{p}\right) K_{iu}^{f_C}(x(p)),        \tag{B2}
$$
where $p\notin C$ always ranges over unused pool primes. The subscript $C$ allows $f$ to depend on the retained table. For $f=\mathcal F_k$ reversal interchanges the two children in every factor. The recursion of $H_q$ by a split into halves gives $L_0\mathcal F_{k,C}=F_k(C)$. Consequently
$$
 \mathbb E s^U-\mathbb E F_j=\sum_{k=1}^j \mathcal B_k(\mathcal F_k).
                                                                    \tag{B3}
$$
Taking the sum through $h$ gives the unconditional exact identity with $H_n(T)$ in place of $\mathbb E F_j$.

**[PROVED] Scalar evaluation and the disjoint-cell term.** Put $b_y(r)=L_r B_y(x)$. The number of plus signs in this evaluation is the sum of two independent binomial variables with sizes $(S_y+\Sigma_y(x))/2$ and $(S_y-\Sigma_y(x))/2$ and respective parameters $(1+r)/2$ and $(1-r)/2$. This gives $b_y$ by a one-dimensional convolution. For a kernel use the same rule with the two positions removed and then insert the four corner choices. No exponentially long sign list is needed. The integrands are polynomials, with $\int_0^1(1-r)r^m\,dr=1/((m+1)(m+2))$ for integer $m\ge0$. The exact second derivative is
$$
 \sum_y b_y''(r)\prod_{w\ne y} b_w(r)
 +\sum_{y\ne z} b_y'(r)b_z'(r)\prod_{w\ne y,z}b_w(r).             \tag{B4}
$$
The second sum is the bilinear contribution of disjoint cells. These two sums are retained with their signs.

**[PROVED]** At $k=1,2$ there is an explicit evaluation. For a nonempty cell of size $S$, scalar $\Sigma$, and $d\in\{1,3\}$ let
$$
 P_{d,\epsilon}(r)=
 \left(\frac{d+r\epsilon}{d+1}\right)^{(S+\Sigma)/2}
 \left(\frac{d-r\epsilon}{d+1}\right)^{(S-\Sigma)/2}.
$$
With both $\epsilon=\pm1$ in each sum,
$$
 \begin{aligned}
 q=2:\quad b_y(r)&=1-t\sum_\epsilon P_{1,\epsilon}(r),\\
 q=4:\quad b_y(r)&=1+4t^2 2^{-S}-2t\sum_\epsilon P_{3,\epsilon}(r)
                  +t^2(1-2t2^{-S})\sum_\epsilon P_{1,\epsilon}(r).
 \end{aligned}                                                    \tag{B5}
$$
An empty cell gives $s^q$. For $q=2$ the two terms in the sum are the all-equal probabilities. For $q=4$ expand the two factors $H_2(m)=1-2t2^{-m}+t^2\mathbf1_{\{m=0\}}$. The averages of $2^{-J}$ and $2^{-(S-J)}$ give the pair with $d=3$. Differentiation for $r<1$ gives
$$
 \frac{P'}{P}=\frac{d\epsilon\Sigma-rS}{d^2-r^2},\qquad
 \frac{P''}{P}=\frac{(d\epsilon\Sigma-rS)^2-(d^2+r^2)S+2dr\epsilon\Sigma}{(d^2-r^2)^2}.
$$
At $r=1$ the derivatives of the polynomials themselves are used.

### B.2. Exact row symmetrization

**[PROVED]** Start from the entire uniform $h$-row injection. Choose any ordered list of $h-k+1$ distinct row indices independently of the row values. Use the first $h-k$ of them as $C$ and the last as $p$. Averaging (B2) over all these choices leaves it unchanged by exchangeability. For $M\ge2$ an additional genuine prime $p'$ sampled uniformly without replacement from the remaining population gives the exact identity, for real functions $A,W$ of a completing prime,
$$
 \mathbb E_p[A(p)W(p)]=\bar A\bar W+
 \frac{M-1}{2M}\mathbb E_{p\ne p'}[(A(p)-A(p'))(W(p)-W(p'))].       \tag{B6}
$$
Bars denote the full unused-prime average. Expand the product and subtract the diagonal to obtain (B6). One may take $A(p)=(\ell_i\ell_u/p)$ and $W(p)=K_{iu}^{f_C}(x(p))$. For the original cell telescope one may instead take $A=B_y-H_q(S_y)$ and $W$ the product of the other actual factors before $y$ and the other fair factors after $y$. Then the two factors depend on disjoint positions, and $W(p)-W(p')$ is itself a sum over $z$ before $y$ of $B_z(p)-B_z(p')$ times the earlier factors at $p$ and later factors at $p'$ with $y,z$ omitted. This gives a second disjoint-cell expression. The scalar term $\bar A\bar W$ is present in both uses of (B6).

### B.3. Polynomial total weight, uniformly in the core

**[PROVED] Lemma B2.** For $H=\log(T+2)$ and $f=\mathcal F_{k,C}$,
$$
  \sum_{i\ne u}|K_{iu}^f(x)|
    \le \int_0^1(1-r)\sum_{i\ne u}|L_r^{-iu}\partial_{iu}f(x)|\,dr
    \ll_s H^3.                                                   \tag{B7}
$$
This holds for every $k,C,x$. Here $x$ is the sign vector in the kernel. The fixed real shift in the clock occurs only through $T$.

**[PROVED] Proof.** Each of the $S_y$ objects in a parent can be assigned independently to a descendant box $\beta$ of that parent, with probabilities $p_{i\beta}=(1+r x_i\sigma_\beta)/q$, where $\sigma_\beta=\pm1$ specifies the half. The resulting average of $s$ raised to the total empty count is precisely $L_r f$. Omit $i,u$ and denote by $A$ the empty boxes of the remaining allocation, by $U_-$ their number, and by $y_i,y_u$ the parents of $i,u$. Denote the descendant boxes of $y$ by $Q_y$ and put $\tau=(1-s)/s$. Then the integrand before averaging the remaining allocations is
$$
 s^{U_-}\left[\tau^2 a_i a_u-(\tau+\tau^2)c_{iu}\right],
 \quad
 a_i=\frac1q\sum_{\beta\in A\cap Q_{y_i}}\sigma_\beta,\quad
 c_{iu}=\mathbf1_{\{y_i=y_u\}}\frac{|A\cap Q_{y_i}|}{q^2}.        \tag{B8}
$$
Indeed adding an object to a previously empty box multiplies the weight by $1+\tau$. When both objects choose the same empty box the correct factor is $1+\tau$ instead of $(1+\tau)^2$. Differencing their two half choices gives signed box weights $\sigma_\beta/q$ and proves (B8). In absolute value (B8) is at most
$$
 (\tau+2\tau^2)q^{-2}s^{U_-}
 \sum_{\beta\in Q_{y_i},\ \gamma\in Q_{y_u}}
            \mathbf1_{\{\beta,\gamma\in A\}} .
$$

Write $\lambda_\beta=\sum_{i\in I_y}p_{i\beta}$ for $\beta\in Q_y$. For a box with $\lambda_\beta>5H$ the chance that it is empty after omitting two objects is at most $e^{2-5H}$. Summing terms with either box of this kind costs at most $2T^2 e^{2-5H}$ before the factor $\tau+2\tau^2$. For the other terms, $0\le r<1$ gives
$$
 \frac{S_y}{q}\le\frac{\lambda_\beta}{1-r},\qquad
 \sum_{i\in I_y}\frac{1}{q(1-p_{i\beta})}
 \le \frac{S_y}{q}+\frac{2\lambda_\beta}{q(1-r)}
 \le \frac{10H}{1-r}                                             \tag{B9}
$$
since $1-p_{i\beta}\ge(1-r)/2$.

Let $U_f$ be the empty count after restoring the two objects and $A_f$ the final empty set. This full allocation has the same law for every omitted pair. If both boxes were empty, charge their contribution to the event that the restored objects still avoid them. The expectation of $s^{U_-}\mathbf1_{\{\beta,\gamma\in A\}}$ is at most the expectation of $s^{U_f}\mathbf1_{\{\beta,\gamma\in A_f\}}$ divided by this avoidance probability, since $U_f\le U_-$. There are three cases.

1. For distinct parents the inverse probability is $1/((1-p_{i\beta})(1-p_{u\gamma}))$. The same expression holds for $\beta=\gamma$ in a single parent. Summing in $i,u$ with their $q^{-2}$ weight costs at most $(10H/(1-r))^2$ per ordered pair of final empty boxes by (B9).
2. In one parent with $\beta\ne\gamma$ and $q\ge8$, each object avoids both boxes with probability at least $1-4/q\ge1/2$. The total cost per ordered pair is at most $4(S_y/q)^2\le(10H/(1-r))^2$.
3. In one parent with $\beta\ne\gamma$ and $q=2,4$, discard the requirement that $\gamma$ be empty and charge only the event that $\beta$ stays empty. This costs at most $4(10H/(1-r))^2$ per final empty $\beta$, by (B9) and the at most four choices of $\gamma$.

Thus the sum of absolute derivatives is at most
$$
 (\tau+2\tau^2)
 \left[2T^2e^{2-5H}+\frac{100H^2}{(1-r)^2}
       \sup_{v\in\mathbb Z_{\ge0}} s^v(v^2+4v)\right].            \tag{B10}
$$
For each fixed $0<s<1$ the supremum is finite. Multiply by $1-r$ and integrate to $1-1/T$. The remaining interval costs at most $1/2$ by $|\partial_{iu} f|\le1$ and the at most $T^2$ ordered pairs. This proves (B7). The estimate is for fixed $s$ and need not be uniform as $s$ approaches zero or one.

### B.4. The starting correction as a bilinear form

**[PROVED under (D)] Lemma B3.** At $k=j+1$ write $Y_0=\Lambda_{j+1}$ and $X(b)$ for the value of $\Lambda_j$ after assigning signs $b$ in the next row. With $a_q=1-2/q$ put
$$
 X(b)=\frac q2\sum_y(a_q^{J_y(b)}+a_q^{S_y-J_y(b)}),\qquad
 c_0=t(1+\lambda),\quad c=\frac{c_0}{1+Y_0},\qquad
 \mathcal G_C(b)=1-\exp[-c(X(b)-Y_0)].                           \tag{B11}
$$
This function is globally even and has absolute value at most $e^{c_0}$. Its sign is unrestricted. In particular it need not be a positive-part test for an individual panel. Then
$$
 \mathbb E[1-e^{-tV_h}]=\mathcal B_{j+1}(\mathcal G)+o(1).          \tag{B12}
$$

**[PROVED under (D)] Proof of the normalization.** Write $X=X(x(p))$. By the one-deletion estimate (14) of *Prism Antipodal Load*, slot exchangeability and conditional Markov,
$$
  (\lambda-X)_+=o_{\Pr}(1),\qquad
  |Y_0-\lambda|/(1+X)=o_{\Pr}(1).
$$
For the second assertion, on a good $j$-panel select a uniform further row deletion. Markov bounds the probability of any fixed relative error by the deterministic bound for the directional average divided by that error. The complementary panel event has vanishing probability. Thus $(1+Y_0)/(1+X)=O_{\Pr}(1)$. Equation (17) of that manuscript at $j+1$ bounds the small-parent part of $X-Y_0$ divided by $1+Y_0$ by $o_{\Pr}(1)$, for the cutoff $l=o(\log h)$ used in (29). Since $V_h$ is the positive part of the complementary contribution,
$$
  |\lambda+V_h-X|/(1+X)=o_{\Pr}(1).
$$
To justify the exponential comparison without any integrability assumption, pass along any subsequence, extracting a further one where these relative errors and $(\lambda-X)_+$ tend to zero almost surely. On each such realization, every sequence of indices has a further sequence with $X$ tending to a finite limit $z\ge\lambda$ or to infinity. In the first case $Y_0\to\lambda$, $V_h\to z-\lambda$, and $c(X-Y_0)\to t(z-\lambda)$. In the second $Y_0=o(X)$, $V_h\to\infty$ and $(X-Y_0)/(1+Y_0)\to\infty$. The difference of the two exponential tests vanishes in both cases. Their uniform bounds give
$$
       \mathbb E[1-e^{-tV_h}]=\mathbb E\mathcal G_C(x(p))+o(1).
$$

**[PROVED] Fair comparison in (B12).** In $L_0$, the individual split means are $w_y=q(1-1/q)^{S_y}$ and $\sum_y w_y=Y_0$. Independence of the fair splits and direct binomial evaluation give
$$
 \operatorname{Var}_{0}X=\sum_y w_y^2
    \left(\frac{(1+z)^{S_y}+(1-z)^{S_y}}2-1\right),
       \qquad z=(q-1)^{-2}.
$$
The bracket is bounded by $(S_y z)^2 e^{S_y z}/2$. Since $q\ge4$, $q^2 z\le16/9$, $qz\le4/9$, the bracket times $w_y$ is at most $2q^{-1}(S_y/q)^2e^{-S_y/(2q)}$. Consequently $\operatorname{Var}_0 X\ll Y_0/q$ uniformly over all parents. On the nonnegative axis the absolute derivative of $u\mapsto1-e^{-c(u-Y_0)}$ is at most $ce^{c_0}$. Hence
$$
 |L_0\mathcal G_C|\le c e^{c_0}\sqrt{\operatorname{Var}_0 X}
                    \ll_{s,x}q^{-1/2}.
$$
Together with (B1) and the preceding normalization this proves (B12).

**[PROVED] Lemma B4.** For $f=\mathcal G_C$ in (B11) the left side of (B7) and its integral upper bound are $O_{s,x}(H^3)$ as well.

**[PROVED] Proof.** Omit $i,u$, and let $J_{y,+}^-,J_{y,-}^-$ count the two signs left in each parent. Set
$$
 v_y^-=a_q^{J_{y,+}^-}+a_q^{J_{y,-}^-},\qquad
 X_-=(q/2)\sum_y v_y^-.
$$
Inserting $i$ with sign $\epsilon$ reduces $X_-$ by $A_i(\epsilon)=a_q^{J_{y_i,\epsilon}^-}$. Inserting both $i,u$ reduces $X_-$ by the sum of the two single reductions less $d_{iu}=(2/q)\mathbf1_{\{y_i=y_u,\ \epsilon_i=\epsilon_u\}}A_i(\epsilon_i)$. Thus the exponential in (B11) at the restored vector is
$$
 e^{cY_0-cX_-} e^{c A_i(\epsilon_i)}e^{c A_u(\epsilon_u)}e^{-c d_{iu}} .
$$
With the last factor replaced by one the four-corner difference is a product of two first differences. Restore that factor using $|1-e^{-c d_{iu}}|\le c d_{iu}$. Since $0\le A_i\le1$, $c\le c_0$ and $cY_0\le c_0$, the absolute mixed derivative is bounded by
$$
  e^{3c_0-cX_-}
  \left(c^2v_{y_i}^-v_{y_u}^-+
                 (2c/q)\mathbf1_{\{y_i=y_u\}}v_{y_i}^-\right).
                                                                    \tag{B13}
$$

For a parent with $(1-r)S_y/q>5H$ the average of $v_y^-$ at the interpolation point is at most $2\exp(-(1-r)(S_y-2)/q)$. Indeed each included position chooses either specified sign with probability at least $(1-r)/2$, and the expectation of the corresponding factor $a_q^{\mathbf1_{\{\text{specified sign}\}}}$ is at most $1-(1-r)/q$. Since $v_y^-\le2$, all ordered pairs meeting such a parent cost $O_{s,x}(T^2 e^{-5H})$ in total.

For the other pairs restore both positions and write $v_y$ for the full power sums. Deterministically $v_y^-\le a_q^{-2}v_y\le4v_y$, since $q\ge4$. Also $X_-\ge X$. The law of this restored allocation is common to all pairs. Put $D=5H/(1-r)$. Over the retained low-load parents
$$
    \sum_y S_y v_y\le2D X,\qquad
    \sum_y S_y^2 v_y/q\le 2D^2 X.
$$
Summing (B13) now costs at most
$$
  e^{3c_0}D^2\sup_{v\ge0}e^{-v}(64v^2+16v)
$$
by setting $v=cX$. Integrating with weight $1-r$ to $1-1/T$, and using $|\mathcal G_C|\le e^{c_0}$ on the residual interval, proves the assertion. The scalar evaluation of this kernel uses $e^{cY_0}$ times a product of one-cell exponentials, each averaged by the convolution preceding (B4).

### B.5. Necessary and sufficient signed comparison

**[REDUCED] Under (D).** At every fixed clock shift the exact remaining conjecture in this formulation is
$$
 \boxed{\displaystyle
 \sum_{k=1}^{\lceil\log_2 h\rceil}\mathcal B_k(\mathcal F_k)
       -e^{-(1-s)\lambda}\mathcal B_{\lceil\log_2 h\rceil+1}(\mathcal G)
        \longrightarrow0 }                                      \tag{B14}
$$
for $s$ in any fixed dense subset of $(0,1)$. Indeed (B3) and the uniform generating-function bound (28) of *Prism Antipodal Load* give $\mathbb E F_j=\mathbb E e^{-tX}+o(1)$. The proof of (B12) gives $\mathbb E e^{-tX}=e^{-t\lambda}(1-\mathcal B_{j+1}(\mathcal G))+o(1)$. This also follows by summing (23) through $j$ in that manuscript and using (29). Therefore the displayed difference in (B14) equals $\mathbb E s^U-e^{-t\lambda}+o(1)$. If it vanishes on the dense set, any subsequential limits of all integer probabilities give a power series agreeing with the Poisson one there, by the geometric tail bound for $s<1$. Continuity and uniqueness of power series identify every coefficient and their total mass is one. Conversely convergence in distribution gives (B14) by boundedness. The probability of completion equals the probability of zero holes.

**[PROVED]** Equations (B7) and (B13) give a deterministic $O_{s,x}(h^3\log h)$ bound on the total kernel mass in (B14), including all depths and the starting correction, since $\log(T+2)=O(h)$. For example, choose any deterministic upper bound $D_h=C_{s,x}h^3\log h$ from these estimates for all sufficiently large $h$. Divide each signed kernel, including its prefactor in (B14), by $D_h$ and use its absolute value as a subprobability weight on the corresponding ordered pair, row and retained panel, with the original panel and row probabilities as base measures. Assign the unused mass to a zero test. A signed expectation of the quadratic character against these normalized weights of size $o(1/D_h)$ is precisely (B14).

**[OPEN]** The weights depend on the same row through the complementary scalar sums. Leaving $i,u$ out of each kernel does not make that kernel statistically independent of their signs. The polynomial bound on total mass alone gives neither the cancellation in (B14) nor the individual vanishing of the top correlation in (B12).

## R. Finite checks and scope of the evidence

**[PROVED] Exact checks.** All programs use Python's standard library. The replay constructs the original primes in increasing order and skips exactly the dyadic row interval. Every panel has distinct rows. Auxiliary finite sums test the identities used in the proof. Neither the asymptotic big-O constants of the large sieves nor the assumptions on zeros are numerical outputs.

| Program | What is checked |
|---|---|
| check_gates.py | 768 rational mixed differences, 768 separating-direction checks, 1,536 binomial subset identities in (G5)–(G6), and six exact ordered pair-moment calculations with the correct injection denominator |
| check_thresholds.py | 4,500 exact restoration inequalities and 10,041 extension counts. Rational lattice interpolation and numerical scalar majorants on central parents at heights 8, 10, 12, 14. The slope tests evaluate both sides of the exponent budgets |
| window.py | 4,752 complete panels at four small parameter pairs. Exact clock nesting, mean rate, second-moment and 47,520 alternating brackets. Floating-point Taylor remainder checks on the actual projected counts |
| bilinear_check.py | 3,865 finite generating-function splits, 163 high-precision exponential corrections, 7,366,568 ordered position pairs accounted for by grouping, 798 prime covariances and 1,900 checks of the mixed derivative bound |
| scalars.py | 288 ordered panels over 24 parameter settings. Sign-sum formula, designated gaps, multi-coordinate differences, upper-layer and terminal finite residuals |

**[EMPIRICAL]** In the exhaustive check at $h=4,Y=64,x=0,s=1/2$, the two terms in (B4) at $k=1$ were $0.0134795427$ and $-0.0014930547$. At $k=2$ they were $0.0099098699$ and $-0.0006633104$. There is partial cancellation at this height. The combined comparison (B14) was $0.0299445346$, with a remaining finite error $0.0170213092$ and actual generating function discrepancy $0.0469658438$. No limiting sign is inferred.

**[EMPIRICAL]** The table shows sample means at $h=14,x=0$ using 12 panels in each row. Here $V$ uses the finite cutoff $\lceil 2\sqrt{\log h}\rceil$ and the scalar threshold in (S1) uses $\varepsilon=1/2$.

| $Y$ | $\Lambda_1$ | $\Lambda_2$ | $V$ | Scalar tail $C_h$ |
|---:|---:|---:|---:|---:|
| 2,744 | 1.07991 | 1.00259 | .00497 | .70643 |
| 16,384 | 1.04501 | 1.00378 | .00263 | .69275 |
| 223,151 | .95653 | .98319 | .00366 | .71343 |
| 10,761 | 1.02736 | 1.00488 | .00258 | .71694 |
| 68,896 | 1.00963 | .98931 | .00282 | .70556 |
| 1,202,605 | .99440 | .98396 | .00128 | .70606 |

**[EMPIRICAL]** At these heights the asymptotic localization in (S2) is quantitatively poor. The scalar cutoff still retains much of the central mass. At $h=14,Y=h^3$ the mean normalized error $|V-C_h|/(1+\Lambda_j)$ was $.35115$. The half-depth signed sum in (S13) averaged $-.02615$ and its limiting comparison expression averaged $.16218$. These are diagnostics of the finite remainders. Using either comparison as a high-precision numerical proxy here would be unwarranted.

**[EMPIRICAL]** The scalar polynomial construction (C2) on a parent of size $311$ at $h=14$ used degree 12 and produced fair excess $8.69\cdot10^{-8}$. The finite degree-six interpolation certificate in the same example was only $4.60\cdot10^{-5}$. The latter does not yet force a large norm. The asymptotic statements concern the moving degree and growing lattice.

**[OPEN] Remaining comparison.** The row primes in (B14) determine the weight and the two tested signs simultaneously. The proofs above localize this dependence and resolve specified ranges of the load and clock. They leave its cancellation at polynomial $Y$ undetermined.
