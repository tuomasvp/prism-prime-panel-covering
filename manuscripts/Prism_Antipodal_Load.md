# Rare cells and deletion of prime rows

**20 December 2026 · A continuation of the linear-load argument**

## 1. A relative estimate on the actual exponential

**[PROVED under (D)] Theorem 1.** Put $L=\log h$. Fix positive $A,B,C,C_0$. Under Dirichlet GRH, take any deletion depth satisfying
$$
  q=2^k,\qquad \frac m q\le C L,\qquad k\le C_0h/L .
$$
There is a fixed $D>0$ such that with $t=\lceil DL\rceil$, except on a set of retained prime panels of probability $O(n^{-B})$,
$$
 \boxed{\quad
   \underset{|F|=t}{\operatorname{avg}}\,
       |\Lambda_{k+t,F}-\lambda|
         \le h^{-A}(1+\Lambda_k).
       \quad}                                                     \tag{1}
$$
The average runs over all subsets of the retained row coordinates of cardinality $t$. All cells enter the loads without truncation. For example $k=\lceil\log_2(h/\log h)\rceil$ is allowed. All constants are fixed before $h$ tends to infinity. The exceptional set can be chosen simultaneously for the $O(h)$ initial segments by increasing $B$.

**[PROVED under (D)] Corollary 1.** Write $V_*=\Lambda_k-\Lambda_{k+t}$ along the original nested row sequence. Then
$$
 \begin{split}
 \|\Lambda_k-\lambda\|_{L^2}
   &\le (1+o(1))\|V_*\|_{L^2}+O_x(h^{-A}),\\
 \mathbb E\frac{|\Lambda_k-\lambda|}{1+\Lambda_k}
   &\le \mathbb E\frac{|V_*|}{1+\Lambda_k}+O_x(h^{-A}).
 \end{split}                                                    \tag{2}
$$
In the first inequality take $B$ large enough. In particular set $k=\lceil\log_2(h/L)\rceil$. One may use the following sufficient hypothesis for the linear loads with any fixed $A>0$ and the corresponding $D$.
$$
    \sum_{j=2}^{k+t}\|\Delta_j\|_{L^2}=o(1)
      \quad\Longrightarrow\quad \|\Lambda_1-\lambda\|_{L^2}=o(1).
                                                                    \tag{3}
$$
The proposed $\max_{2\le j\le k+t}\mathbb E\Delta_j^2=o(L^{-2})$ suffices. There is no additional factor of $h$ at one special starting step. The signed block difference in (2) also permits cancellation among the $t$ steps.

**[OPEN]** The bound (1) is relative to $1+\Lambda_k$. It does not assert an absolute $O(h^{-A})$ bound on the left. Neither side of (2) has been proved to vanish throughout its logarithmic range. Section 6 gives a separate estimate for one deletion and Section 7 deals with the last prime. The full Poisson–Gumbel assertion is open.

### Model and normalizations

**[PROVED] Definitions.** Let $Y\to\infty$, $h=Y^{a+o(1)}$, $0<a<1/2$, $n=2^h$, $T=\lfloor n(\log n+x)\rfloor$, $m=T/n$, $\lambda=e^{-x}$ and $\alpha=ne^{-m}=\lambda+O_x(n^{-1})$. Use the first $T$ increasing primes $\ell\equiv17\pmod {32}$ outside $(Y,2Y]$. The $h$ rows are a uniform ordered injection of primes from $\mathcal P=(Y,2Y]\cap\mathbb P$. Write $P=|\mathcal P|$. A bit records the Legendre sign $(\ell/p)$. All expectations on panels are for this law. The input (D) is Dirichlet GRH, including zeta. No change of the prime table or column order occurs.

**[PROVED]** After deleting the last $k$ slots write
$$
 d=h-k,\quad N=2^d=n/q,\quad X_y=\#\{i\le T:\text{retained label of }\ell_i=y\},
 \quad \mu=qm,\quad Z_y=(X_y-\mu)/\sqrt\mu .
$$
Use uniform measure on the $d$-cube for $\mathbb E_y$, inner products and unadorned norms. Write
$$
 \Lambda_k=n\mathbb E_y(1-1/q)^{X_y},\quad
 \Delta_j=\Lambda_{j-1}-\Lambda_j,\quad
 U=\Lambda_0,\qquad 0^0=1 .
$$
Deleting $F$ merges its $2^t$-point faces. Write $X'_B=\sum_{y\in B}X_y$, $q'=2^t q$, and $\Lambda_{k+t,F}=n\mathbb E_B(1-1/q')^{X'_B}$, with uniform measure on faces $B$ of that direction.

**[PROVED] Proof of (2) and (3) from (1).** On each retained panel,
$$
 |\Lambda_k-\lambda|\le
 \operatorname{avg}_F |\Lambda_k-\Lambda_{k+t,F}|+
 \operatorname{avg}_F |\Lambda_{k+t,F}-\lambda|.
$$
The second term is bounded by (1) plus $(n+\lambda)$ times the bad-panel indicator. The first has panel $L^2$ norm at most $\|V_*\|_{L^2}$ by Jensen and slot exchangeability. Absorb $h^{-A}\|\Lambda_k-\lambda\|_{L^2}$ on the left and use $B>2A+4$. Division before expectation proves the bounded version. The two telescopes from $k+t$ to $k$ and from $k$ to 1 give (3). No orthogonality has been assumed.


## 2. Transfer of a matrix moment

**[PROVED under (D)] Lemma 1.** Let $k\le C_0h/L$, including $k=0$. Let $V$ be any deterministic real $N\times r_0$ matrix with orthonormal columns and with each row of squared norm $r_0/N$. Suppose $1\le r_0\le N n^{-\delta}$ for a fixed $0<\delta<1$. Given $B>0$, there exist $\eta>0$ and an absolute $C_1$ such that for $1\le p\le\eta L$ integral,
$$
 \left\|V^\top\operatorname{diag}(Z_y^{2p})V\right\|_{\rm op}
       \le (C_1 p)^p                                               \tag{4}
$$
except with probability $O(n^{-B})$. Any fixed $p$ is allowed eventually. At $p=1$ the left side is at most $1+o(1)$ with this probability guarantee. Each matrix is fixed before sampling. The estimate holds jointly for $n^{o(1)}$ listed matrices by increasing $B$.

**[PROVED under (D)] Arithmetic input.** Here is a derivation retaining only one power of the logarithm of the modulus. For a nonprincipal character of modulus $Q$, the sum of $\chi$ over any initial interval is bounded by $Q$. Partial summation gives $|L(z,\chi)|\ll Q(2+|\Im z|)$ for $1/2<\Re z\le4$. Under (D) there is an analytic logarithm in this half-plane, with bounded value at $2+iw$ by the Euler product. Put $\epsilon=1/\log X$ for large $X$. On the circle of radius $3/2-\epsilon/4$ centered at $2+iw$, the real part of this logarithm is at most $O(\log(2Q(2+|w|)))$. Borel–Carathéodory on radius $3/2-\epsilon/2$ and then Cauchy's derivative estimate give
$$
 |L'/L(\sigma+iw,\chi)|\ll \epsilon^{-2}\log(2Q(2+|w|))
 \qquad(1/2+\epsilon\le\sigma\le 1+\epsilon).
$$
For half-integral $X$, use truncated Perron on $-L'/L$ at $1+\epsilon$ to height $X^3$. The error is $O(X^{-2}\log^2 X)$ by summing $\log j\,(X/j)^{1+\epsilon}\min(1,1/(X^3|\log(X/j)|))$, separating $X/2<j<2X$. Shift to $1/2+\epsilon$ without poles. The vertical integral costs $O(\sqrt X\,\log^3 X\log(2QX))$, and the horizontal integrals cost $O(X^{-2}\log^2 X\log(2QX))$. Removing prime powers and applying partial summation therefore gives the same conservative bound as for the vertical integral for $\sum_{\ell\le X}\chi(\ell)$ over primes. Rounding the endpoint only changes the convention for the half-integer cutoff. This proof works also for the fixed progression twists. For related explicit estimates see Ernvall-Hytönen and Palojärvi, [arXiv:2003.01925](https://arxiv.org/abs/2003.01925). We use no numerical constants from that paper.

**[PROVED under (D)] Slot transfer.** The last column has size $\asymp n h^2$ by the prime number theorem in the fixed progression. By reciprocity, products on distinct column primes give nonprincipal quadratic characters of log modulus $O(sh)$ for $s$ positions. Expanding one prescribed atom on just those positions, the relative error from $2^{-s}$ on a single pool prime is at most
$$
     2^s(1+s)hY^{-1/2}(\log Y)^{O(1)}.
$$
This uses no expansion of an occupancy event. For $s\le4r\eta L$ and any fixed integer $r$ the error is at most $h^{-\nu}$ for some $\nu>0$ by taking $4r\eta\log2<1/(2a)-1$. We can also require $1+4r\eta\log2+2\nu<1/a$.

For a prescribed tuple put $f_j(p')=2^s\mathbf1_{\{\text{slot }j\text{ matches}\}}-1$. Then $|\mathbb E_{p'} f_j|\le h^{-\nu}$ and $\mathbb E_{p'} f_j^2\le3\cdot2^s$. For $u$ active slots $D'$ their joint centered product average equals
$$
 \frac{[\prod_{j\in D'}z_j]\prod_{p'\in\mathcal P}
      (1+\sum_{j\in D'}z_j f_j(p'))}{(P)_u}.
$$
The falling factorial denominator enforces all exclusions. On circles of radius $h^\nu/P$, the inequality $\log|1+z|\le\Re z+|z|^2/2$ bounds the log modulus by $u+O(u^2 h^{2\nu}2^s/P)=u+o(u)$. Also $P^u/(P)_u=\exp(O(h^2/P))$. Cauchy's bound is at most $(e^2 h^{-\nu})^u$. Truncating the slot expansion of $\prod_j(1+f_j)$ at $u_0=\lceil C_2 h/L\rceil$ therefore has additive error in the probability divided by its fair value at most
$$
   \sum_{u>u_0}\binom hu(e^2h^{-\nu})^u\le n^{-A_0}
$$
for any fixed $A_0$ by increasing $C_2$. Expanding the retained centered products gives the signed functional
$$
 \mathfrak T F=\sum_{D'\subseteq[d],\ |D'|\le u_0}
          \sum_{I\subseteq D'}(-1)^{|D'|-|I|}\mathbb E_I F .        \tag{5}
$$
In $\mathbb E_I$ only the slots in $I$ are kept genuine. The remaining signs are averaged as independent fair bits at the original positions in the polynomial calculation. These are comparison sums. Their coefficients sum to one, with total absolute mass $\sum_{u\le u_0}\binom du2^u=n^{o(1)}$.

**[PROVED under (D)]** For products of normalized counts $X_y/\mu$ of degree $s\le4r\eta L$, first identify coincident positions. Incompatible prescriptions contribute zero. A partition into $l$ distinct positions contributes error at most $n^{-A_0}(T)_lN^{-l}/\mu^s\le n^{-A_0}$ for large $h$. The partition count is $\exp(O(L\log L))=n^{o(1)}$. This proves transfer to (5) with arbitrary fixed power saving for polynomials of that degree and coefficient sum $n^{O(1)}$ in normalized counts. Choose $A_0$ to absorb that coefficient sum. There is no clipping in this transfer.


### Matrix estimate in the comparison sums

**[PROVED under (D)]** Fix $I$ and its actual primes. The $E=2^{|I|}=n^{o(1)}$ exposed types have sizes $B_a=T/E\,(1+O(n^{-1/2+o(1)}))$ uniformly. Indeed a nonempty product of exposed row primes with a progression twist is nonprincipal, its log conductor is $O(h\log h)$, and the relative error costs at most $E n^{-1/2+o(1)}$ by the preceding prime estimate. Removing the dyadic interval costs at most $P$ positions. Each type allocates its $B_a$ positions independently and uniformly to $J=N/E$ labels in (5).

Start with independent Poisson variables of means $\mu_y=B_a/J$ within a type. Conditioning every type sum to equal $B_a$ gives exactly those multinomials. By Stirling the inverse probability of the conditioning is at most $\exp(O(E\log(T+2)))=\exp(n^{o(1)})$. This cost will be used only for a very small failure probability in the comparison calculation.

**[PROVED]** Take $W_y=Z_y^{2p}$ and $\widetilde W_y=\min(W_y,h^{12p})$. The standardized mean shift is $n^{-1/2+o(1)}$ since $\mu=n^{o(1)}$. For the independent Poisson variables $\mathbb E W_y\le(C_3 p)^p$ by bounding the centered exponential moment at arguments $\pm\sqrt p$ in standardized units and using $(2p)!p^{-p}$. Indeed $p/\mu=o(1)$ and the log moment generating function is $O(p)$ at those arguments. Clipping changes the expectation negligibly by Cauchy and the exponential tail. In the conditional multinomial comparison each marginal is binomial. Both binomial and Poisson have $\Pr(|Z_y|>h^6)\le 2\exp(-\Omega(h^6))$ by the exponential moment at arguments $\pm1$. In particular the conditional probability of any clipping is negligible even after multiplication by $n^{O(L)}$.

**[PROVED]** Let $v_y^\top$ denote the rows of $V$ and $H_y=v_yv_y^\top$. Then $\sum H_y=I$ and $H_y^2=(r_0/N)H_y$. For independent clipped weights put $S=\sum_y(\widetilde W_y-\mathbb E\widetilde W_y)H_y$. For any positive integer $l$,
$$
 \mathbb E\|S\|_{\rm op}^{2l}\le
 r_0(C_4 l h^{24p}r_0/N)^l .                                    \tag{6}
$$
To prove it use an independent copy and Jensen, then insert independent signs in the symmetric differences $B_y=(\widetilde W_y-\widetilde W_y')H_y$. Multiplying the signs by independent absolute standard Gaussians divided by their mean increases the convex moment by Jensen. Hence it suffices to bound $(\pi/2)^l\mathbb E_G\operatorname{tr}[(\sum G_yB_y)^{2l}]$. For $S_G=\sum G_y B_y$, Gaussian integration by parts gives terms $\operatorname{tr}(B_y S_G^j B_y S_G^{2l-2-j})$, $0\le j\le2l-2$. In the eigenbasis of $S_G$ the absolute value is at most $\operatorname{tr}(B_y^2 S_G^{2l-2})$ by weighted arithmetic–geometric mean on the two eigenvalues in absolute value and symmetry of the squared matrix entries. For $l=1$ it is equality. Summation gives a recursion factor $(2l-1)\|\sum B_y^2\|_{\rm op}$, and $\sum B_y^2\preceq h^{24p}(r_0/N)I$. Iteration proves (6).

**[PROVED under (D)]** Use $l=\lfloor n^{\delta/4}\rfloor$ in (6). The probability of operator norm exceeding $n^{-\delta/8}$ is at most $\exp(-\Omega(n^{\delta/4}\log n))$ since $h^{24p}=n^{o(1)}$. This absorbs the conditioning cost above. The large value of $l$ is used only on the independent comparison variables. To transfer back take a **fixed** integer $r>4(B+4)/\delta$, chosen before $\eta$. Center the compressed matrix at $c_p I$, where $c_p$ is the $2p$th standardized central moment of a Poisson variable of mean $\mu$. The difference of the Poisson means of $W_y$ from $c_p$ is $n^{-1/2+o(1)}$. For instance compare the centered exponential generating functions on $|z|=1$ and pay $(2p)!=n^{o(1)}$ for coefficient extraction. Thus each comparison expectation of
$$
      \operatorname{tr}\left[\big(V^\top\operatorname{diag}(W_y-c_p)V\big)^{2r}\right]
$$
is at most $r_0(2n^{-\delta/8})^{2r}$ plus a term smaller than any fixed power of $1/n$. On the failure set the multinomial raw counts are at most $T$, giving a trace bound $n^{O_r(L)}$. The clipping failure was bounded directly under conditioning.

Expand the cyclic trace. Each entry of $VV^\top$ is at most one in absolute value. The coefficient sum in normalized counts is at most $N^{2r}((4\mu)^p+c_p)^{2r}=n^{O(1)}$ because $p=O(L)$ and $\log\mu=O(h/L)$. The degree is $4rp$. Apply (5), using the absolute coefficient mass only for the short-slot comparison errors. The resulting nonnegative trace expectation on the genuine table is $\le n^{1-\delta r/4+o(1)}$ plus an arbitrarily small inverse power. Markov at norm one proves (4), increasing $C_1$ if necessary. At $p=1$ use a norm threshold $n^{-\delta/16}$ and double $r$. This proves the claimed sharpening.


## 3. Rare supports and antipodal pairs

**[PROVED] Lemma 2.** On the cube let $P_t$ flip a uniformly chosen set of exactly $t$ distinct bits and average the resulting values. Write $\Pi$ for the orthogonal projection onto the span of the normalized sign monomials of degrees $j$ with $|1-2j/d|\ge \omega$, where $0<\omega<1$ is fixed. Let $V$ be the corresponding orthonormal columns in Euclidean normalization, and let $K_p=\|V^\top\operatorname{diag}(Z^{2p})V\|_{\rm op}$. Then every function $u$ supported on $|Z|\ge R$ satisfies
$$
 \|\Pi u\|^2\le K_p R^{-2p}\|u\|^2,\qquad
 |\langle u,P_tu\rangle|\le
  \left(K_p R^{-2p}+
     \max_{|1-2j/d|<\omega}|a_t(j)|\right)\|u\|^2.               \tag{7}
$$
An empty maximum is taken as zero. Here the exact eigenvalues satisfy, for $z=1-2j/d$,
$$
 a_0=1,\quad a_1=z,\qquad
 (d-s)a_{s+1}=dz a_s-s a_{s-1}\quad(1\le s<d).                 \tag{8}
$$

**[PROVED] Proof.** For every $v$ in the range of $\Pi$, the restriction of $v$ to $|Z|\ge R$ has squared norm at most $K_pR^{-2p}\|v\|^2$. Duality gives the first assertion simultaneously for all $u$, even when the weights are selected after seeing the table. The monomial eigenvalue is the expected product of $t$ draws without replacement from $j$ minus ones and $d-j$ plus ones. Multiplying the sampled product by the population sum gives (8) on separating the previously drawn elements from the rest. Orthogonal decomposition into the two invariant subspaces gives (7), since $\|P_t\|_{\rm op}\le1$. This only diagonalizes the flip operator. No termwise character estimate for a missing-set indicator occurs.

**[PROVED]** The squared row norm of $V$ is its rank divided by $N$. The rank fraction is at most $2\exp(-d\omega^2/2)$ by the exponential moment of a sum of independent signs. Thus (4) applies with fixed $\delta>0$ depending on $\omega$. At $\omega=1/2$ and $t\le d/20$ the maximum in (7) is at most $(7/10)^t$. Indeed the first two bounds hold and $(.5d/.7+s/.49)/(d-s)<1$ for $s\le d/20$.

**[PROVED] Lemma 3.** For $t\ge1$ put
$$
 g_y=\sqrt n(1-1/q')^{2^{t-1} X_y},\qquad
 u_y=g_y\mathbf1_{\{Z_y<-R\}},\qquad
 G=\max_{Z_y\ge-R}g_y .
$$
For each $F$ let $b_F$ be the fraction of its faces with $X'_B/q'<m-\epsilon$, and put $\bar b=\operatorname{avg}_F b_F$. Then
$$
 \operatorname{avg}_F\Lambda_{k+t,F}\le
 n(1-1/q')^{q'(m-\epsilon)}
   +2G\|g\|\sqrt{\bar b}+\langle u,P_tu\rangle .                \tag{9}
$$
All terms here are defined on one finite prime panel.

**[PROVED] Proof.** For $y\in B$, write $y^F$ for the antipode obtained by flipping $F$. The geometric mean of $g_yg_{y^F}$ over $B$ is exactly $n(1-1/q')^{X'_B}$, as each summand $X_y$ occurs twice and $2\cdot2^{t-1}=|B|$. Replace this mean by the arithmetic mean only on bad faces. On their pairs with at least one endpoint outside the tail, use $G$ on that endpoint and Cauchy on the second, counting both orientations. Average over $F$ and use $\operatorname{avg}\sqrt{b_F}\le\sqrt{\bar b}$. For the remaining pairs drop the bad-face restriction by positivity. This gives (9). For $t=1$ the two antipodal products on a face are equal, and without the restriction the exact directional identity is $\Lambda_{k+1,\{i\}}=\mathbb E_y g_y g_{y^i}$.

## 4. Proof of Theorem 1

**[PROVED under (D)]** Write $v=m/q$. For $q\ge2$,
$$
 g_y^2\le n e^{-X_y/q},\qquad
 \|g\|^2\le e^{v}\Lambda_k+\alpha,\qquad
 G\le\sqrt\alpha\,\exp(R\sqrt v/2).                               \tag{10}
$$
For $X_y\le\mu$ the log ratio to $n(1-1/q)^{X_y}$ is bounded by $X_y/(2q^2(1-1/q))\le v$ using the series for $-\log(1-1/q)$. For $X_y>\mu$ the first upper bound is at most $\alpha$. This proves (10).

Choose $\omega=1/2$, $p=\lfloor\eta L\rfloor$ with Lemma 1, and $R=K\sqrt L$. Choose the fixed $K$ so large that
$$
 (C_1p/R^2)^p\le h^{-(A+C+4)} .
$$
This is possible since $p\ge\eta L/2$ eventually. We have $\|g\|^2\ll_x h^C(1+\Lambda_k)$ and $G\ll_x h^{K\sqrt C/2}$. Choose $D$ sufficiently large that
$$
 D\log(10/7)>A+C+4,\qquad
 D\log2>4A+K\sqrt C+C+10 .
$$
Equations (4), (7) and (8) now give
$$
       \langle u,P_tu\rangle\ll_x h^{-A-4}(1+\Lambda_k).
$$

**[PROVED under (D)]** Take $\epsilon=h^{-A-1}$. On every coarser cube apply (4) with $p=1$ and the constant subspace, giving $\mathbb E_B (X'_B-q'm)^2/(q'm)\le2$. The number of choices of $F$ is at most $h^t=n^{o(1)}$, so the total failure probability is $O(n^{-B})$ after increasing the power used in the lemma. Each deleted subpanel has the correct injection law, regardless of dependence between the choices. Thus
$$
 b_F\le\frac{2m}{q'\epsilon^2}\le 2CL\,h^{2A+2-D\log 2}.
$$
The second term of (9) is $o(h^{-A})(1+\Lambda_k)$ by the displayed choice of $D$. The first is at most $\alpha e^\epsilon$. In the other direction, Jensen for every $F$ gives
$$
 \Lambda_{k+t,F}\ge n(1-1/q')^{q'm}
        \ge \alpha\exp(-m/q')=\lambda-o(h^{-A}).
$$
Here $m/q'\le CL\,2^{-t}$. The bound for the mean excess in (9) therefore bounds the mean **absolute** discrepancy after adding twice the uniform lower error. All errors are $o(h^{-A})(1+\Lambda_k)$, proving (1).


## 5. What can be proved on the last cube

**[PROVED under (D)] Theorem 2.** Fix any $B>0$. Except on panels of probability $O(n^{-B})$, the following holds simultaneously for all nonempty subsets $S$ of the actual holes:
$$
 \frac{\#\{(y,i): y\in S,\ y^i\in S\}}{h|S|}=o(1).              \tag{11}
$$
In particular the probability of a neighboring hole when a uniform hole and then a uniform coordinate are selected tends to zero, with the statistic set to zero when there is no hole. No bound on $U$ is assumed. The same conclusion holds for subsets of cells with $X_y\le (1-\epsilon)\mu$ at any fixed $k$, for fixed $\epsilon>0$ and with $h$ replaced by $d$.

**[PROVED under (D)] Proof.** On this support $|Z|\ge\epsilon\sqrt\mu$. Take $p=1$ in (7) for any fixed $\omega>0$. Then $\|P_1u\|^2\le(\omega^2+2/(\epsilon^2\mu))\|u\|^2$ by separating the same invariant subspaces. Apply this to the indicator of any such $S$. At $k=0$ take $\epsilon=1$ for holes. Send $\omega$ to zero after $h$ grows. To obtain a deterministic $o(1)$ outside $O(n^{-B})$, apply the result for $\omega=1/l$ at power $B+1$ and increase integer $l\ge2$ in steps only after the corresponding probability bound is below $n^{-B}$ and the displayed second term is below $1/l^2$. The support inequality is simultaneous and costs no union over $S$.

**[PROVED under (D)]** There is stronger decay for more than one flip. For fixed $\epsilon>0$, any $u$ supported on $|Z|\ge\epsilon\sqrt\mu$ satisfies
$$
 \|P_t u\|\le\left((7/10)^t+\exp(-c_a L^2)\right)\|u\|,
 \qquad 1\le t\le d/20,                                          \tag{12}
$$
outside the same type of exceptional set. Here the positive constant can also depend on $B,C_0,\epsilon$. Use $\omega=1/2$, $p=\lfloor\eta L\rfloor$ and take square roots of the two squared spectral contributions. The leakage is at most $(C_1p/(\epsilon^2\mu))^{p/2}$ and $\mu\gg h$. This proves (12) simultaneously in $t$.

**[PROVED under (D)]** For fixed $k\ge1$ put $f_y=\sqrt{n(1-1/q)^{X_y}}$. Then
$$
  \frac{\|P_1 f\|^2}{1+\Lambda_k}=o(1).
$$
Indeed $-q\log(1-1/q)>1$. Choose a small $\epsilon>0$ so that this remains greater than one after multiplication by $1-\epsilon$. On $X_y\ge(1-\epsilon)\mu$ we have $f_y^2=O_x(e^{-c h})$. Apply the proof of (11) to the rest using $\|f\|^2=\Lambda_k$.

**[OPEN] Exact distinction at $\Delta_2$.** At $k=1$ the fine load uses $f^2=n2^{-X_y}$, while the actual directional value of $\Lambda_2$ uses the products of $g_y=\sqrt n(3/4)^{X_y}$. The ratio of their squares is exactly
$$
             g_y^2/f_y^2=(9/8)^{X_y}.                            \tag{13}
$$
Thus the preceding result on $P_1 f$ does not bound $\Delta_2$. At $X_y=m+O(1)$ the ratio is $n^{\log(9/8)+o(1)}$. In particular a bound of $h^{-A}$ on a normalized operator at every fixed $A$ would by itself leave a divergent upper bound after this conversion. The missing estimate concerns the actual weights, including contributions from cells with $X_y$ of order $m$.

## 6. A single additional deletion suffices at the central scale

**[PROVED under (D)] Theorem 3.** Suppose $q/h$ lies in a fixed compact subset of $(0,\infty)$. For every fixed $B>0$, outside probability $O(n^{-B})$,
$$
 \Lambda_k\ge\lambda-o(1),\qquad
 \operatorname{avg}_{1\le i\le d}|\Lambda_{k+1,\{i\}}-\lambda|
         \le o(1)(1+\Lambda_k).                                 \tag{14}
$$
Consequently
$$
 \|\Lambda_k-\lambda\|_{L^2}
       \le (1+o(1))\|(\Delta_{k+1})_+\|_{L^2}+o(1).
                                                                    \tag{15}
$$
In particular $k=\lceil\log_2 h\rceil$ suffices for (15). For convergence in probability it suffices to have $\mathbb E[(\Delta_{k+1})_+/(1+\Lambda_k)]\to0$.

**[PROVED under (D)] Proof of the empirical normal approximation used here.** Under uniform $y$ on the realized cube, $Z_y$ and the pairs $(Z_y,Z_{y^i})$ converge respectively to a standard normal and two independent standard normals, uniformly in the choice of direction, outside probability $O(n^{-B})$ in the deterministic-error sense used in (11). The one-cell assertion also holds after any single further deletion. Here are details ensuring the required probability strength.

For each fixed monomial of these one or two standardized variables, average it over $y$. In each sum (5) first use the independent Poissons of §2. The mean is within $n^{-1/2+o(1)}$ of the corresponding standardized Poisson moment or product of moments at mean $\mu$, by the same generating function estimate as in §2. For a fixed direction, pairing the two orientations makes these independent blocks of size two. Clip $|Z|$ at $h^6$ in this concentration calculation. Averages of the resulting bounded independent blocks have deviations greater than $n^{-1/4}$ with probability at most $\exp(-n^{1/3})$ for large $h$, by the bounded-variable exponential inequality since $N=n^{1+o(1)}$ and the bounds are fixed powers of $h$. This absorbs conditioning on the exposed type totals. Remove clipping by the conditional binomial estimate of §2. In (5) transfer a sufficiently large fixed even power $2r$ of the centered empirical average. The mean of that power is at most $n^{-r/2+o(1)}$ plus an arbitrarily small inverse power. The coefficient cost is $n^{O_r(1)}$ since the monomial degree is fixed. Markov at $n^{-1/8}$ and a union over all directions give the claim for each fixed moment, including after any one further deletion.

The standardized Poisson moments converge to Gaussian moments by expansion of the moment generating function at zero. Diagonalizing the moment orders as in (11), the method of moments gives the stated weak limits. In detail the second moments give tightness, higher even moments give uniform integrability of each lower monomial, and the Gaussian law is determined by its moments. If uniformity failed, a sequence of offending directions and panels inside those good sets would contradict the same argument.

**[PROVED under (D)] Proof of (14).** Pass along any subsequence with $v=m/q$ convergent, and denote its limit by $v_0$. With $t=1$ write $g$ as in Lemma 3. On compact intervals of $Z$ the limits are
$$
   f^2\longrightarrow\lambda e^{-\sqrt{v_0}Z-v_0/2},
   \qquad
   g\longrightarrow\sqrt\lambda e^{-\sqrt{v_0}Z/2-v_0/8}.
$$
These follow by the second-order log expansion since $\mu/q^3=o(1)$. Their Gaussian means are $\lambda$ and $\sqrt\lambda$. On $Z\ge-R$ both functions are bounded for fixed $R$. Truncation below at $-R$, followed by $R\to\infty$, gives the lower bound on $\Lambda_k$ and the corresponding uniform lower bound on all $\Lambda_{k+1,\{i\}}$.

Put $u=g\mathbf1_{\{Z<-R\}}$ and $w=g-u$. The empirical pair limit shows that $\langle w,P_1w\rangle$ tends to the square of the truncated Gaussian mean, at most $\lambda$. Also $\|w\|$ stays bounded in the iterated limit since the untruncated Gaussian second moment is $\lambda e^{v_0/4}$ and $v_0$ lies in a fixed compact interval. By (10), $\|g\|^2\ll_x1+\Lambda_k$ with a constant depending on that interval. By (7) with $p=1$ and the same squared-norm calculation as for (11),
$$
 \|P_1u\|\le(\omega+\sqrt2/R)\|u\|.
$$
The sum of the two cross terms and the tail term in $\langle g,P_1g\rangle$ is bounded in absolute value by $(2\|w\|+\|u\|)\|P_1u\|$. Divide by $1+\Lambda_k$, send $R\to\infty$, then $\omega\downarrow0$. This gives the upper estimate for the mean. The individual lower bounds give (14) with the absolute value inside the directional average. The compact subsequence argument removes the restriction on $v$. Diagonal choices with increasing probability powers give deterministic errors tending to zero as in (11).

**[PROVED under (D)]** On the same event, $|\Lambda_k-\lambda|$ is at most the average of $(\Lambda_k-\Lambda_{k+1,\{i\}})_+$ plus $o(1)(1+\Lambda_k)$. Take $B>4$, absorb the small multiple of the left-hand norm and apply Jensen as in (2). This proves (15). Division by $1+\Lambda_k$ before integration proves the bounded version.


## 7. Removing small parents from both outstanding estimates

**[PROVED under (D)] Theorem 4.** Write $\delta_0=1/(2a)-1>0$. At an actual $k$-step split condition on the $h-k$ retained rows. For $k\ge2$ write $b_q=1-1/q$, $a_q=1-2/q$, $S_y=X_y$ and let $J_y$ be the number of plus signs of a single uniform unused prime on this cell. Define
$$
 w_y=q b_q^{S_y},\qquad D_y=\frac q2(a_q^{J_y}+a_q^{S_y-J_y})-w_y.
$$
Thus $\sum D_y=\Delta_k$ without a centering assumption. Fix $0<c<\delta_0/(2\log 2)$ and let $D_{\le}=\sum_{S_y\le c L}D_y$. For some $\nu>0$ independently of the realized parent table, writing $\mathbb E_p$ for the genuine next-prime average, one has
$$
 \mathbb E_p D_{\le}^2\le
 \sum_{S_y\le cL} w_y^2
 \left(\frac{(1+z)^{S_y}+(1-z)^{S_y}}2-1\right)
 +O(h^{-\nu})\Lambda_k^2,\qquad z=(q-1)^{-2}.                    \tag{16}
$$
In particular, for an absolute $C_5$,
$$
 \mathbb E_p\left(\frac{D_{\le}}{1+\Lambda_k}\right)^2
    \le \frac{C_5}q\sup_{S_y\le c L}
       \big[(S_y/q)^2 e^{-S_y/(2q)}\big]+O(h^{-\nu}) .          \tag{17}
$$
The empty supremum means zero. At **$k=2$** the term in the sum of (16) is exactly
$$
      16\left(\tfrac12(5/8)^{S_y}
                +\tfrac12(1/2)^{S_y}-(9/16)^{S_y}\right).
$$

**[PROVED under (D)] Proof.** On any prescribed $s\le2cL$ positions the sign atoms of the unused prime have relative errors $\le h^{-\nu}$ by §2. Removing the retained primes adds only $O(2^s h/P)$ in relative error, absorbed on decreasing $\nu$. For a given cell the nonnegative split value $B_y=D_y+w_y$ has fair mean $w_y$. Its fair second moment divided by $w_y^2$ is the half-sum of the powers in (16), by the binomial theorem. Products $B_y B_{y'}$ on distinct cells have fair mean $w_y w_{y'}$ since their positions are disjoint. Relative error for any nonnegative test of those atoms is at most the maximum relative atom error. In particular for $W=\sum_{\le}w_y$, $V$ the diagonal sum in (16), we get
$$
   \mathbb E_p D_{\le}^2
   \le V+h^{-\nu}(V+3W^2).
$$
Here $V/W^2$ need not be bounded when $W>0$. To obtain (16), separate the diagonal terms. For $S\le cL$, $(1+z)^S\le h^{c\log(10/9)}$ at $q\ge4$. **For the diagonal alone** the atom cost uses $cL$ positions, so its saving exponent may be taken arbitrarily close from below to $\delta_0-c\log 2$. This exceeds $c\log(10/9)$ by the choice of $c$. Apply this stronger estimate to $B_y^2$ and the original estimate to the cross terms, and decrease $\nu$ once more. This proves (16).

For $S=S_y$ the half-sum minus one is at most $(Sz)^2 e^{Sz}/2$ by the even binomial terms. Now $z\le 16/(9q^2)$ and $qz\le4/9$ for $q\ge4$. Multiplying by $w_y\le q e^{-S/q}$ gives at most $C_5 q^{-1}(S/q)^2 e^{-S/(2q)}$. Sum against $w_y$ and divide by $(1+\Lambda_k)^2$ to obtain (17).

**[PROVED under (D)] Consequences.** For any $K_h\to\infty$ the sum of the $L^2$ norms of $D_{\le}/(1+\Lambda_k)$ over $K_h\le k\le O(L)$ tends to zero by the geometric series in $2^{-k/2}$. For any fixed $k\ge2$ it tends to zero if $\min_y S_y\to\infty$ in probability. For convergence of the unnormalized small-parent term in $L^2$ at fixed $k$ it suffices additionally that $\Lambda_k^2$ be uniformly integrable. This follows by the same estimate before division, splitting at a fixed large load and then using uniform integrability. This removes a part of the actual exponential residual with a number of tested positions increasing with $h$.

**[PROVED] Minimum from convergence over the clock.** For a fixed $k\ge1$, if $\Lambda_k(x)\to e^{-x}$ in probability for every fixed $x$, the convergence is uniform in probability on compact intervals by monotonicity and a finite grid. If a parent has size at most $s$ at $x$, its first further hit reduces the load by at least $b_q^s$. Choose a later fixed $x'$ with $e^{-x'}<b_q^s/2$. If no such hit occurs the load at $x'$ is at least $q b_q^s$. Otherwise a jump on that compact interval contradicts uniform convergence to a continuous function, with high probability. Hence the minimum diverges. No such conclusion is inferred from a single value of $x$.

### A last-prime comparison with the full multiplicity kept

**[PROVED under (D)] Theorem 5.** At $k=1$ the parent has size $S_y$, and $w_y=2^{1-S_y}$. Its contribution $I_y(p)$ to $U_p$ is two if empty, and otherwise the indicator of constancy on its positions. Let $A=\mathbb E_p U_p$, $W_{\le}=\sum_{S_y\le l} w_y$, $U_{\le}=\sum_{S_y\le l} I_y(p)$ and use $>$ for the complement. For $l\le c_1 L$ with $c_1<\delta_0/\log 2$ one has, uniformly in every core,
$$
 \left|(A-\Lambda_1)-(\mathbb E_p U_>-W_>)\right|
       \le h^{-\nu_1} W_{\le}                                     \tag{18}
$$
for some $\nu_1>0$. For any $l=o(L)$ and any fixed $j$, on cores with no empty parent,
$$
  \left|\mathbb E_p(U_{\le})_j -
       \sum_{y_1,\ldots,y_j\ {\rm distinct},\ S_{y_i}\le l}
                   \prod_i w_{y_i}\right|
       \le h^{-\delta_0+o(1)} W_{\le}^j.                           \tag{19}
$$
These are statements for the single unused-prime population.

**[PROVED under (D)] Proof.** For the rate, use the two constant assignments at each nonempty parent. Empty parents agree exactly. For (19), any $j$ distinct nonempty parents involve at most $jl=o(L)$ distinct positions. Their $2^j$ constant assignments are disjoint, and the same relative atom estimate applies to their sum. Summation over the ordered distinct parents proves (19), with all ordered multiplicities intact.

**[PROVED under (D)]** If $\Lambda_1$ is tight and $\min_y S_y\to\infty$ in probability then, for $l=o(L)$,
$$
 \mathbb E\,d_{\rm TV}\big(\mathcal L_p(U_{\le}),\operatorname{Pois}(W_{\le})\big)\to0 .
                                                                    \tag{20}
$$
For each $j\ge2$ the distinct sum in (19) differs from $W_{\le}^j$ by at most $\binom j2\max_{S_y\le l} w_y\,W_{\le}^{j-1}$, by retaining a repeated pair. On any sequence of cores with bounded load and diverging minimum, pass to a subsequence along which $W_{\le}$ converges. The conditional factorial moments converge to those of the corresponding Poisson law by (19). Higher moments give uniform integrability, and the Poisson law is moment determinate. Weak convergence of integer laws to that law gives TV convergence by summing over a fixed finite set first. The subsequence argument is uniform for bounded load and a minimum exceeding any deterministic divergent cutoff. Choose such a slowly diverging cutoff with high probability, then use tightness and boundedness of TV.

**[REDUCED under (D)] A terminal test avoiding a separate mean assumption.** Take $l=\lfloor\sqrt L\rfloor$. For $0<s<1$, order the long parents in any deterministic order, set $C_y=U_{\le}+\sum_{z<y,\ S_z>l}I_z(p)$ and put
$$
 \mathcal R(s)=\sum_{y:S_y>l}
   \prod_{z>y,\ S_z>l}(1-(1-s)w_z)
      \mathbb E_p[s^{C_y}(I_y(p)-w_y)] .
$$
For large $h$ there are no empty long parents. Replace one factor at a time in the actual product. This yields the exact identity
$$
 \mathbb E_p s^{U_p}=
    \mathbb E_p s^{U_{\le}}\prod_{y:S_y>l}(1-(1-s)w_y)
       -(1-s)\mathcal R(s).                                      \tag{21}
$$
Consequently if $\Lambda_1(x')\to e^{-x'}$ in probability at every fixed clock $x'$, then at the clock $x$ the full **marginal** Poisson law is equivalent to $\mathbb E\mathcal R(s)\to0$ for every $s$ in any fixed dense subset of $(0,1)$. Indeed (20) handles the short term. For the long product $\sum_> w_y^2\le 2^{1-l}\Lambda_1=o_{\Pr}(1)$, so the first term on the right of (21) tends in mean to $\exp(-(1-s)\lambda)$. Use boundedness. For sufficiency, any subsequential limits of the individual count probabilities then have these generating function values by the geometric tail bound for $s<1$. Continuity, uniqueness of power series and the unit mass of the Poisson coefficients rule out escape. The reverse implication follows immediately from (21). The Gumbel completion assertion would follow from $\{T_*\le T\}=\{U=0\}$.

**[OPEN]** The expectation in (21) still samples one prime against all the previous long parents. The unmarked estimate (18) does not give this signed comparison. This formulation allows large rare incidences without requiring a first-moment convergence theorem. It leaves the signed test itself open.


## 8. One bounded test at all remaining depths

**[PROVED under (D)] Theorem 6.** A separate last-prime rate comparison is avoidable for weak convergence. The following reduction also dispenses with the unbounded mean-square remainder at $k=2$. It leaves a signed estimate for large cells. Take any $0<s<1$, $l=\lfloor\sqrt L\rfloor$. Define a deterministic function by the recursion
$$
 H_1(S)=s^{\mathbf1_{\{S=0\}}},\qquad
 H_q(S)=2^{-S}\sum_{a=0}^S\binom Sa H_{q/2}(a)H_{q/2}(S-a).
$$
Its value is the generating function of the number of unoccupied boxes in the finite calculation allocating $S$ objects independently to $q$ boxes. This interpretation follows by splitting the boxes in two. In particular $0\le H_q\le1$. Put
$$
 F_k=\prod_y H_q(S_y),\qquad B_y(p)=H_{q/2}(J_y)H_{q/2}(S_y-J_y).
$$
These are functions evaluated on the genuine table. Thus $F_0=s^U$, and $F_{k-1}=\prod_y B_y(p)$ for the actual new row.

Write $P_{\rm sh}(p)=\prod_{S_y\le l} B_y(p)$, use any fixed order of the larger cells and define the conditional quantity
$$
 R_k(s)=
 \sum_{S_y>l}\left(\prod_{\substack{z>y\\ S_z>l}}H_q(S_z)\right)
 \mathbb E_p\left[
 P_{\rm sh}(p)
 \left(\prod_{\substack{z<y\\S_z>l}}B_z(p)\right)
 (B_y(p)-H_q(S_y))\right].                                       \tag{22}
$$
Then $|R_k(s)|\le1$ and, for some $c_a>0$ uniformly in every retained panel, $s$, and $1\le k\le h$,
$$
  \left|\mathbb E_p F_{k-1}-F_k-R_k(s)\right|
                      \le O_a(e^{-c_a\sqrt L}).                  \tag{23}
$$
Moreover the **sum** of these absolute errors over $1\le k\le h$ is $o(1)$ for every fixed $s<1$. This assertion requires no prior tightness, no minimum-cell estimate and no conditional independence. At $k=1$ the quantity in (22) is exactly $-(1-s)\mathcal R(s)$.

**[PROVED under (D)] Proof.** Telescope only the factors with $S_y>l$. The sum (22) is the conditional expectation of the short product times the difference between two products in $[0,1]$. This proves its bound by one. The error in (23) is identically
$$
 \left(\mathbb E_p P_{\rm sh}(p)-\prod_{S_y\le l}H_q(S_y)\right)
                       \prod_{S_y>l}H_q(S_y).                   \tag{24}
$$
It remains to estimate the short product without any bound on the number of its factors.

For $S_y\le l$ put $D'_y=1-B_y(p)$, $b_y=1-H_q(S_y)$, $b=\sum b_y$. Choose an even $r$ asymptotic to $\gamma\sqrt L$ for a fixed sufficiently small $\gamma>0$ with $\gamma\log2<\delta_0/2$. For any $j\le r$ distinct short parents the relative atom estimate on at most $rl$ distinct positions implies
$$
 \left|\mathbb E_p\prod D'_y-\prod b_y\right|
      \le h^{-\nu}\prod b_y
$$
for a fixed $\nu>0$. This holds even for zero right-hand side, by nonnegativity. The equality for the fair comparison follows from disjoint positions and the recursion. Set $z=\min(1,r/(8b))$, using one if $b=0$. The even and odd alternating product bounds through $r$ and $r-1$ on $\prod(1-zD'_y)$ compare its expectation to $\prod(1-zb_y)$ with error at most
$$
       h^{-\nu}e^{zb}+(zb)^r/r!
               \le h^{-\nu}e^{r/8}+(e/8)^r .
$$
Indeed the $j$th elementary symmetric sum of the $zb_y$ is at most $(zb)^j/j!$, and the two fair truncations differ by the order-$r$ term. When $z<1$ the product at one is bounded above by the product at $z$ and the latter fair product is at most $e^{-r/8}$. This proves (23) in both cases. This use of low orders is confined to the short cells.

For $q>2l$ the error is zero if there is no short parent. Otherwise at least $q-l$ boxes in that parent are necessarily empty, even after any particular first split. Both short products in (24) are bounded by $s^{q-l}$. The sum over such dyadic $q$ is $o(1)$ by the geometric series. The other $O(\log(l+2))$ errors sum to $o(1)$ by (23). This proves the total error claim.

**[REDUCED under (D)] Corollary 2.** For the full clock, the sole signed comparison
$$
        \sum_{k=1}^h\mathbb E R_k(s)\ \longrightarrow\ 0             \tag{25}
$$
for every $s$ in a dense subset of $(0,1)$ is equivalent to the Poisson law. Indeed the telescope gives
$$
       \mathbb E s^U=H_n(T)+\sum_{k=1}^h\mathbb E R_k(s)+o(1).
$$
The finite fair calculation at the root has factorial moments $(n)_r(1-r/n)^T\to\lambda^r$ for each fixed $r$, hence $H_n(T)\to e^{-(1-s)\lambda}$. The generating function argument of §7 proves the equivalence. This is a reduction. A bound on the signed sum remains necessary for this argument.

**[REDUCED under (D)] A logarithmic version.** Take $j=\lceil\log_2 h\rceil$. It suffices that
$$
 \mathbb E\min\left(1,\frac{(\sum_{S_y>l}D_y)_+}{1+\Lambda_{j+1}}\right)=o(1)
        \quad\text{at }k=j+1,\qquad
 \sum_{k=1}^{j}\mathbb E R_k(s)=o(1)                               \tag{26}
$$
for a dense set of $s$ as above. Only parents of size exceeding $l$ require a new discrepancy bound. The short-parent factors inside the marks in (22) have been retained.

**[PROVED under (D)] Proof of sufficiency.** At $k=j+1$ use (17) with the smaller cutoff $l$. The normalized short discrepancy tends to zero in mean. Since
$$
 \frac{(\Delta_{j+1})_+}{1+\Lambda_j}
       \le\min\left(1,\frac{(\Delta_{j+1})_+}{1+\Lambda_{j+1}}\right),
$$
(14) implies $\Lambda_j\to\lambda$ in probability. We show $F_j\to e^{-(1-s)\lambda}$ under just this conclusion.

For any deterministic sequence of these panels with $\Lambda_j\to\lambda$, use the finite allocation interpretation in each parent. Each of its $q$ descendant boxes has empty probability $p_y=b_q^{S_y}$. Their sum over all boxes is $\Lambda_j$ and $\max p_y\le\Lambda_j/q$. For any fixed $r$, independent multiplication of these probabilities over ordered distinct boxes therefore gives $\Lambda_j^r+o(1)$, by the repeated-pair bound. When $a\le r$ distinct boxes lie in the same parent their true joint probability in the finite calculation is $(1-a/q)^{S_y}\le p_y^a$. For $q>2r$ the log ratio has absolute value $\le C_r S_y/q^2$ by the log series, and is zero for $a\le1$. Hence the total factorial-moment deficit is bounded, for $r\ge2$, by
$$
 C_r\Lambda_j^{r-2}\sum_y w_y^2 S_y/q^2.
$$
This follows by selecting a repeated-parent pair and summing the other probabilities without restrictions. Since $S_y/q\le\log(q/w_y)$ and $\max w_y\le\Lambda_j=O(1)$, the sum is $O_\lambda((1+\log q)/q)$. Thus the factorial moments converge to the Poisson ones. Applying this deterministic argument along almost surely converging subsequences proves convergence in probability of $F_j$. Now use boundedness and telescope (23) only up to $j$. This proves (26) is sufficient.

**[OPEN]** The signed long-parent term at $k=2$ in (22) contains the actual product over other parents sharing the same prime. Equations (16) and (23) handle short contributions, while (26) still needs cancellation in the long contributions. Neither (25) nor (26) is established by the directional comparison (1).


## 9. Extending the cutoff through every sublogarithmic parent size

**[PROVED under (D)] Theorem 7.** In the summed error assertion of Theorem 6, and in (25) and (26), one may replace $l=\lfloor\sqrt L\rfloor$ by **any** nonnegative integer $l=o(L)$. The individual explicit rate in (23) remains the statement for its original cutoff. For a fixed $0<s<1$ and any $c<\delta_0/(2\log 2)$, one has, uniformly for $l\le c L$, $q\ge4$, and every retained core,
$$
 |\mathbb E_p F_{k-1}-F_k-R_k(s)|
           \ll_s (1+\log q)^2/q+h^{-\nu} .                       \tag{27}
$$
In particular this controls the summed contribution of all these short cells for growing $k$, even when the predicted load is arbitrarily large.

**[PROVED] A uniform estimate for the finite allocation calculation.** For any collection of parents, each with $q\ge2$ boxes, let $W=\sum w_y$ for the collection and $G(r)=\prod_y H_q(S_y;r)$, where the second argument replaces $s$. Then for fixed $s<1$,
$$
    0\le e^{-(1-s)W}-G(s)\ll_s (1+\log q)^2/q .                  \tag{28}
$$
To prove it let $V_0$ denote the total empty-box count in this finite calculation. Select a box with probability proportional to its probability of being empty. In its parent redistribute all objects currently assigned to it independently and uniformly to the other boxes. This has exactly the law conditional on the selected box being empty, since each independent allocation then has the uniform law on the other $q-1$ boxes. Write $V^*$ for the resulting count. Then $V^*-1\le V_0$, and $G'(r)=W\mathbb E r^{V^*-1}$ by summing over the selected empty indicator. For $0<r<1$,
$$
 0\le G'(r)-WG(r)
       \le W\mathbb E (V_0-V^*+1)=W^2-\mathbb E(V_0)_2 .
$$
Integrating after multiplication by $e^{-Wr}$ gives the upper bound $(W^2-\mathbb E(V_0)_2)/W$ on the difference in (28) for $W>0$. At zero the result is immediate. The deficit equals
$$
 \sum_y w_y^2
  \left[1-(1-1/q)\left(1-\frac1{(q-1)^2}\right)^{S_y}\right]
 \le \sum_y w_y^2\left(\frac1q+\frac{S_y}{(q-1)^2}\right),
$$
with $0^0=1$, by counting ordered pairs in each parent. When $W>2\log q/(1-s)$ use the upper bound $e^{-(1-s)W}\le q^{-2}$ instead. Otherwise $w_y\le 2\log q/(1-s)$ and $S_y/q\le\log(q/w_y)$. Consequently $\max_y w_y(1+4S_y/q)\ll_s(1+\log q)^2$, by $-w\log w\le1/e$ for $0<w\le1$. This proves (28), including empty parents.

**[PROVED under (D)] Proof of (27).** By (24) it suffices to compare only the short products. Use (28) first with $q$ boxes, then with $q/2$ boxes after the actual split. The two exponential parameters are $W=\sum_{\le} w_y$ and $B'=W+D_{\le}$, both nonnegative. Put $f(w)=e^{-(1-s)w}$. Uniformly for $B',W\ge0$,
$$
 |f(B')-f(W)-f'(W)(B'-W)|
       \ll_s (B'-W)^2/(1+W)^2 .
$$
If $|B'-W|\le (1+W)/2$ use the second derivative on the intervening segment, where $(1+W)^2|f''|$ is bounded. Outside that interval use $|f|\le1$ and $\sup_{w\ge0}(1+w)|f'(w)|<\infty$. The atom estimate gives $|\mathbb E_p D_{\le}|\le h^{-\nu} W$. The proof of (16)–(17) works with $W$ throughout in place of $\Lambda_k$, since only short cells were used. Thus $\mathbb E_p D_{\le}^2/(1+W)^2\ll 1/q+h^{-\nu}$. This proves (27).

**[PROVED under (D)] Summability.** For $q>2l$ use $s^{q-l}$ from (24) as well as (27) if needed. More directly, for $q\le h$ there are only $O(L)$ terms costing $h^{-\nu}$, and for $q>h$ use the geometric bound $s^{q-l}$. The tail of $\sum_{k\ge K}(1+k)^2 2^{-k}$ tends to zero as $K\to\infty$. At each fixed $k$, take in the proof of (23) the largest even integer $r\le\gamma L/\max(1,l)$ for sufficiently small $\gamma>0$. Then $r\to\infty$, $rl\le\gamma L$, and $h^{-\nu}e^{r/8}\to0$ after reducing $\gamma$. This proves uniform convergence at the finitely many remaining levels, including the last prime. The two limits prove Theorem 7. The cutoff here concerns the number of positions in a parent. The height $h=Y^{a+o(1)}$ is unchanged.


## 10. A single signed condition on logarithmically many rows

**[PROVED under (D)] Theorem 8.** Set $j=\lceil\log_2 h\rceil$, take any $l=o(L)$ as in Theorem 7 and define on the genuine split from $j+1$ to $j$
$$
   V_h=\left(\sum_{S_y>l} D_y\right)_+,\qquad
   t_s=1-s,\qquad 0<s<1.
$$
There is the following asymptotic formula, with all scalar expectations under the original injection law:
$$
 \boxed{\quad
   \mathbb E s^U-e^{-t_s\lambda}=
       \sum_{k=1}^j\mathbb E R_k(s)
       -e^{-t_s\lambda}\mathbb E[1-e^{-t_s V_h}]+o(1).
       \quad}                                                     \tag{29}
$$
This formulation allows cancellation between the two displayed terms. It requires neither tightness of a load nor a separate last-row rate hypothesis.

**[PROVED under (D)] Proof.** By (14) and slot exchangeability,
$$
  (\lambda-\Lambda_j)_+=o_{\Pr}(1),\qquad
  \frac{|\Lambda_{j+1}-\lambda|}{1+\Lambda_j}=o_{\Pr}(1).
$$
For the second assertion use conditional Markov on the uniformly deleted direction inside the good event, allowing probability one on its complement. In particular $(1+\Lambda_{j+1})/(1+\Lambda_j)=O_{\Pr}(1)$. Equation (17) at $j+1$ therefore gives $|D_{\le}|/(1+\Lambda_j)=o_{\Pr}(1)$. The positive-part map is a contraction, so
$$
 \frac{|V_h-(\Lambda_j-\lambda)_+|}{1+\Lambda_j}
  \le \frac{|\Lambda_{j+1}-\lambda|+|D_{\le}|}{1+\Lambda_j}
       =o_{\Pr}(1).
$$
Consequently $|\lambda+V_h-\Lambda_j|/(1+\Lambda_j)=o_{\Pr}(1)$. On bounded $\Lambda_j$ the exponential is Lipschitz. For $\Lambda_j>K$ and relative error at most $1/4$ both arguments are at least $K/2$ for $K\ge1$. Send $K$ to infinity to deduce
$$
    \mathbb E|e^{-t_s\Lambda_j}-e^{-t_s(\lambda+V_h)}|\to0 .
$$
By (28) the first exponential approximates $F_j$ uniformly, even on panels with large load. Apply the summed version of (23) through $j$ and subtract $e^{-t_s\lambda}$. This proves (29).

**[REDUCED under (D)]** At every fixed $x$, vanishing of the right-hand signed difference in (29) on a dense set in $(0,1)$ is necessary and sufficient for the marginal Poisson law by the argument following (21). The Gumbel limit would follow for the first completion time. Each $R_k$ is bounded by one and the correction is in $[0,1]$. The sum contains only $\lceil\log_2 h\rceil$ terms.

**[OPEN]** An estimate forcing that signed difference to vanish is missing. In particular (29) neither replaces the actual comparison by a fair law at $k=1$ nor infers cancellation of the $k=2$ remainder from (13). A panel with a large fine load and much smaller merged loads can satisfy (1) and (14). The correction in (29) explicitly keeps its cost.


## 11. Replay on the deterministic prime table

**[PROVED] Finite arithmetic.** The independent sieve and residue construction in the replay matches the archived parent profiles and completion histograms for 643 cores with 45,621 unused-prime completions. Checks at $h=3,4$ include 3,865 rational direction and projection cases, 2,309 rational antipodal faces, 27,068 rational marked splits counting repeated subcores, and 7,242 rational checks of the finite allocation kernel including repeats. The last group uses 798 distinct inputs, checking the integral bound with rational Taylor enclosures for the exponential. The recurrence (8) was compared to the exact binomial coefficient formula on all 21 dimension and distance pairs used. Full scripts and outputs accompany the manuscript.

**[EMPIRICAL]** At $h=8,10,12,14$ the replay checks 27,573,504 faces using floating-point arithmetic. The data below use $x=0$, $Y=h^3$, $k=\lceil\log_2h\rceil$ and all the directions indicated. The first two error columns average $|\Lambda_{k+t,F}-1|/(1+\Lambda_k)$ over directions and then cores. The hole-neighbor fraction in (11) uses all completions and assigns zero when there is no hole.

| $h$ | Cores | $t=1$ | $t=3$ | Hole-neighbor fraction |
|---:|---:|---:|---:|---:|
| 8 | 160 | .02707264 | .01222070 | .000836014 |
| 10 | 96 | .01198732 | .00567676 | .000344742 |
| 12 | 48 | .00701393 | .00321196 | .000113735 |
| 14 | 32 | .00413508 | .00204044 | .000013116 |

**[EMPIRICAL]** The bound (9) with (7) at the finite settings $p=1$, $R=2$, $\omega=.7$ and $\epsilon=1/2$ is loose. At $h=14,k=4,t=3$ its mean upper bound was $2.492855$ versus a mean merged load of $.998531$. At $k=1,t=3$ it was $22.253843$ versus $.995588$. No claim of small finite constants is being made.

**[EMPIRICAL]** The finite version of (29) uses $l=\lceil2\sqrt{\log h}\rceil$, $s=1/2$. For the final row we average all unused primes. For earlier rows we use the realized split on the archived ordered path, whose expectation is the conditional average in (22) by iterated expectation. The last column collects the three finite terms omitted in (29), namely (24), $F_j-e^{-t_s\Lambda_j}$ and $e^{-t_s\Lambda_j}-e^{-t_s(\lambda+V_h)}$. The first column of values is the sum of the next three, up to rounding.

| $h$ | $\mathbb E 2^{-U}-e^{-1/2}$ | Sum of marked terms | Signed starting correction | Finite remainder |
|---:|---:|---:|---:|---:|
| 8 | .044846581 | .033725569 | −.007537015 | .018658027 |
| 10 | .014916384 | .010024795 | −.002341633 | .007233221 |
| 12 | .010074287 | .009075973 | −.002477094 | .003475408 |
| 14 | −.000418693 | −.001186388 | −.001228606 | .001996302 |

**[EMPIRICAL]** At $h=14$ the two retained signed terms were both negative. The finite remainder accounts for much of the observed closeness to zero. This sample gives no evidence that the two retained terms have opposite signs at every height. The 1,008 decompositions use 336 cores and three values of $s$ per core. They are dependent checks of identities, not independent samples of a limit. The supplemental 4,096-core dataset is included for the earlier linear-load experiments and was not pooled into these tables.

**[OPEN] Boundary.** The unresolved quantitative question in this manuscript is whether the marked terms in (29) have expectation summing to $e^{-t_s\lambda}\mathbb E[1-e^{-t_sV_h}]+o(1)$ for every fixed $s$ in a dense set. The prime-character estimates proved above control the small-parent part of that comparison. They do not give the needed sign or magnitude when one prime acts on the larger cells and on the marks at the same time.

