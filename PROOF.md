# A separated finite train in vacuum Gowdy

All estimates below concern actual four-dimensional vacuum Gowdy Cauchy evolutions. The number of walls is fixed **before** taking a scale limit; in particular this is not a recurrence theorem or a resolution of generic nonsymmetric vacuum BKL behavior. Alternating curvature-wall and frame-rotation transitions ($p \mapsto 2-p$ and $p \mapsto -p$) ending in low-velocity AVTD behavior were previously described heuristically and numerically by Berger–Garfinkle (arXiv:gr-qc/9710102) and Garfinkle–Weaver (arXiv:gr-qc/0303017); the contribution here is a rigorous, uniform, phase-resolved Cauchy theorem on relatively open families of regular constrained data for any prescribed finite $n \ge 1$, addressing a localized formulation of Conjecture 1.3 of Li (arXiv:2408.12427v1).

## 1. Conventions and statement

Write $t=e^{-\tau}$ and use the vacuum metric
$$
g=N^2(-d\tau^2+t^{-2}dx^2)+t[e^P(dy+Qdz)^2+e^{-P}dz^2],\qquad N=e^{(\lambda-3\tau)/4}.
$$
All functions depend on $(\tau,x)$ only. In the order
$$
U=(V,X,W,Y)=(P_\tau,tP_x,e^P Q_\tau,t e^P Q_x),\quad E=|U|^2,
$$
the equations are
$$
U_\tau=t A U_x+F(U),\quad A(V,X,W,Y)=(X,V,Y,W),
$$
$$
F=(W^2-Y^2,-X,-VW+XY,(V-1)Y-XW),\quad
\lambda_\tau=-E,\quad t\lambda_x=-2(VX+WY).                 \tag{1}
$$
These follow by substitution (independent Ricci check in the script). Conversely integrate $P_\tau,Q_\tau$; differentiating recovers the $X,Y$ equations, successively, by linear uniqueness. For $M=VX+WY$, $M_\tau+M=t E_x/2$, hence both constraints propagate. On a circle require $\int M dx=0$ initially.

**Theorem.** Fix $n\ge1$, $0<d<1/2$, a bounded interval $I$, $J\Subset I$ with nonempty interior, and a fixed large bound $B$. For $L$ sufficiently large take smooth compatible data at $\tau_0\ge K L$, with $K$ sufficiently large depending only on the fixed parameters. On $I$ require
$$
V_0=2n-v(x),\quad d<v<1-d,\quad W_0=e^{-L}w(x),\quad Y_0=e^{-L}y_0(x),
$$
$$
|w|,|y_0|>1/B,\qquad \|(v,w,y_0,P_{0,x})\|_{C^2}<B.       \tag{2}
$$
Use strict bounds with margins on the closure. Then throughout $J$ there are $n$ separated curvature transitions, interleaved with $n-1$ frame transitions, followed by convergence to low velocity. More precisely set $s=\tau-\tau_0$, $m=2n-1$,
$$
D=-\log|W_0Y_0|,\quad r_j=2n-v-j,\quad b_j=\log(2r_j),\quad
T_1=(b_1-\log|Y_0|)/r_1,
$$
$$
T_{j+1}=(D+b_j+b_{j+1}+r_jT_j)/r_{j+1}.                 \tag{3}
$$
All centers and successive gaps are $\asymp L$ uniformly. Divide $[0,S]$, $S=C_*L$ with $S>\sup T_m+L$, at adjacent center midpoints **pointwise**. Choose $C_*$ fixed using (2),(3) before choosing $K$. On cell $j$, put $h=r_j(s-T_j)$. With absolute errors $O(e^{-cL})$ the solution is

| parity | $V$ | $Y$ | $W$ | $X$ |
|---|---|---|---|---|
| odd | $1-r_j\tanh h$ | $\operatorname{sgn}(y_0)r_j\operatorname{sech}h$ | 0 | 0 |
| even | $r_j\tanh h$ | 0 | $\operatorname{sgn}(w)r_j\operatorname{sech}h$ | 0 |

Here and below $c>0$ can decrease between estimates. Also $t|U_x|=O(e^{-cL})$ through the train. For $s\ge S$,
$$
|V_\infty-v|\lesssim e^{-cL},\qquad
|V-V_\infty|+|X|+|W|+|Y|+t|U_x|\lesssim e^{-cL-c(s-S)}.       \tag{4}
$$
The count refers to order-one transitions, not extrema of tiny residuals. For example each odd cell has one connected interval with $|Y|>d/2$, none on even cells or in the tail: at each model threshold crossing the slope is bounded away from zero and (1) gives the same small error for time derivatives. The corresponding assertion holds for $W$ on even cells. Outside growing windows of radius $R$ about the centers the plateau errors are $O(e^{-dR}+e^{-cL})$.

These are relatively open conditions on regular constrained data for each scale, not just a perturbation ball defined by the evolution. For instance take $P_0=\tau_0-L+f$, $Q_{0,x}=e^{-f}y_0$, $Q_{0,\tau}=e^{-P_0-L}w$. All four profiles $f,v,w,y_0$ can vary subject to the bounds. On a circle extend from a slightly larger arc, correcting the mean of $Q_{0,x}$ off the arc by a bump; then correct $\int M$ by varying $W_0$ off the arc where $Y_0\ne0$. Integrate $\lambda_x$. There is no global lower bound on $|Y_0|$ on the circle. A nonconstant $v$ of fixed oscillation gives distinct limiting expansion spectra on the patch (see §5). The conclusion is local, independent of the extension. No uniform bound on unweighted $\lambda_x$ is imposed.

**Common regular slice.** On a circle the open sets can also be pulled back to $\tau=0$, without a uniform size assertion. Indeed let $A_\pm=(V\pm X,W\pm Y)$. Taking the dot product of their characteristic equations with $A_\pm$, the quadratic source is orthogonal and only $\mp A_\pm\cdot(X,Y)$ remains. Thus both null amplitudes are bounded on any finite slab in either direction by Gronwall, since $(X,Y)=(A_+-A_-)/2$. The differentiated continuation argument of §3 and integration of the potentials now give an invertible continuous finite-time flow with continuous inverse on smooth compatible data (use the sup norms of each finite derivative and the difference equations). The periodic constraints persist. This transports openness, not estimates on the size of the pulled-back sets or a count of earlier bounces. One may take $J$ to cover all but an arbitrarily small prescribed coordinate length of the circle by choosing $I$ a longer proper arc before fixing the scale. This is not a uniform statement as the omitted length shrinks.

## 2. The two-wall scattering estimate

First drop $t A U_x$ and start with the same $(V,W,Y)$ on $I$ and $X=0$. This is an auxiliary ODE family parameterized by $x \in I$, not a homogeneous spacetime ansatz. Because $(V^2+W^2+Y^2)'=-2Y^2 \le 0$, any solution remains uniformly bounded by $M_0 := 2n + 1 + 2B$ for all $s \ge 0$, the signs of $W,Y$ persist, and $|W(s)Y(s)| = e^{-D-s}$.

### Dependency order of constants

Throughout Sections 2–4, every positive constant $c_k, C_k$ carries explicit dependence on $(n, d, B)$ only (never on $L$ or $K$):
1. First fix $C_* = C_*(n, d, B)$ in Lemma 2.1 using (2)–(3) alone.
2. Second fix the PDE comparison exponent $C' = C'(n, d, B)$ and its $C^1$ counterpart $C'_1 = C'_1(n, d, B)$ in Lemmas 3.1–3.2 (depending solely on the boundedness radius $2n+3$ and $B$, independent of $L, K$), and then choose $K = K(n, d, B) > \max(C', C'_1)\,C_* + 4$.
3. Third choose $L_0 = L_0(n, d, B, K, I, J)$ sufficiently large so that every exponential factor $e^{-cL}$ and $e^{-\tau_0 + C' S} \le e^{-(K - C' C_*)L}$ closes the bootstraps below.

### Lemma 2.1 (Cell centers, gaps, and inactive tent bound)

*Hypotheses.* Assume (2)–(3) hold on $I$ for fixed $n \ge 1$, $0 < d < 1/2$, $B > 1$, with $L \ge L_1(n, d, B)$.

*Conclusions.* There exist constants $\gamma_0 = \gamma_0(n, d) > 0$, $C_* = C_*(n, d, B) > 0$, and $C_1 = C_1(n, d, B) > 0$, all independent of $L$ and $K$, such that uniformly for $x \in I$ and $j = 1, \dots, m = 2n-1$:
1. $d \le r_j(x) \le 2n$, and $r_j(x) T_j(x) = (2j - 1)L + O_{C^2(I)}(1)$ with $C^2$-norm of the remainder bounded by $C_1$;
2. $T_1(x) \ge \gamma_0 L$, $T_{j+1}(x) - T_j(x) \ge \gamma_0 L$ for $1 \le j \le m - 1$, and $S := C_* L$ satisfies $S \ge \sup_{x \in I} T_m(x) + 2L$;
3. Setting $h_j = r_j(s - T_j)$ and $a_j(s) = \log(r_j \operatorname{sech} h_j)$, the cell midpoints $s_j = \frac{1}{2}(T_j + T_{j+1})$ ($s_0 = 0$, $s_m = S$) satisfy on every cell $[s_{j-1}, s_j]$:
   $$-D - s - a_j(s) \le -\frac{d \gamma_0}{4} L + C_1.$$

*Proof.* By (2), $D = 2L - \log|w y_0| = 2L + O_{C^2}(1)$, $\log|Y_0| = -L + O_{C^2}(1)$, $r_j = 2n - v - j \in [d, 2n - d]$, and $b_j = \log(2r_j) = O_{C^2}(1)$. Induction on $j$ using (3) gives $r_1 T_1 = L + O_{C^2}(1)$ and $r_{j+1} T_{j+1} = D + r_j T_j + O_{C^2}(1) = (2j+1)L + O_{C^2}(1)$. Since $r_{j+1} = r_j - 1$, (3) rewrites as
$$T_{j+1} - T_j = \frac{D + b_j + b_{j+1} + T_j}{r_{j+1}} \ge \frac{2L - C_1}{2n},$$
giving (1) and (2) with $\gamma_0 = (4n)^{-1}$ and $C_* = \frac{2m}{d} + 4$ for $L \ge L_1(n, d, B)$. For (3), $a_j(s) = b_j - r_j |s - T_j| + O(e^{-2|h_j|})$ with $|a_j(s) - (b_j - r_j|s - T_j|)| \le \log 2$. Hence $-D - s - a_j(s)$ differs by at most $\log 2$ from the convex piecewise-affine function $\phi_j(s) := -D - s - b_j + r_j|s - T_j|$ on $[s_{j-1}, s_j]$, whose maximum is attained at an endpoint. At $s_0 = 0$, $\phi_1(0) = -D - b_1 + r_1 T_1 = \log|W_0| = -L + O(1)$. At any interior midpoint $s_j$, (3) gives exact equality of the switched outgoing and next incoming affine functions:
$$-D - s_j - (b_j - r_j(s_j - T_j)) = b_{j+1} - r_{j+1}(T_{j+1} - s_j),$$
and since $T_{j+1} - s_j = \frac{1}{2}(T_{j+1} - T_j) \ge \frac{1}{2}\gamma_0 L$, we have $\phi_j(s_j) \le b_{j+1} - \frac{1}{2} d\gamma_0 L$. At the terminal endpoint $s_m = S$, $r_m = 1 - v < 1 - d$ gives $\phi_m(S) = -D - b_m - (1 - r_m)S - r_m T_m \le -d S + C_1$. Taking $L \ge L_1(n, d, B)$ yields (3). $\square$

### Lemma 2.2 (Uniform $O(e^{-cL})$ two-wall Volterra/bootstrap shadowing and inactive-field bound)

*Hypotheses.* Under the hypotheses of Lemma 2.1, fix $c_0 := \min(d \gamma_0 / 8, d/4) > 0$ (depending only on $n, d$).

*Conclusions.* There exist constants $C_2 = C_2(n, d, B) > 0$ and $L_2 = L_2(n, d, B) \ge L_1$ (both independent of $K$) such that for all $L \ge L_2$, all $x \in I$, and every cell $j \in \{1, \dots, m\}$, the auxiliary flow $U_{\rm aux}(s, x)$ satisfies the table in Section 1 on $[s_{j-1}, s_j]$ with uniform error bound
$$|U_{\rm aux}(s, x) - U_{\rm model}^{(j)}(s, x)| \le C_2 (1 + C_* L)^{3m} e^{-2c_0 L} \le C_2 e^{-c_0 L},$$
including exponential smallness of the inactive field ($|W_{\rm aux}| \le C_2 e^{-c_0 L}$ on odd cells, $|Y_{\rm aux}| \le C_2 e^{-c_0 L}$ on even cells) and the matching cellwise first spatial derivative bound
$$|\partial_x U_{\rm aux}(s, x) - \partial_x U_{\rm model}^{(j)}(s, x)| \le C_2 e^{-c_0 L}, \qquad |\partial_x U_{\rm aux}(s, x)| \le C_2 (1 + L).$$

*Proof.* On odd cells set $u = \log|Y_{\rm aux}|$ (so $u' = V_{\rm aux} - 1$), and on even cells set $u = \log|W_{\rm aux}|$ (so $u' = -V_{\rm aux}$). In either parity, $|W_{\rm aux} Y_{\rm aux}| = e^{-D-s}$ yields
$$u'' = -e^{2u} + e^{-2(D + s + u)}, \tag{5}$$
and switching cells replaces $u$ by $-D - s - u$ (and $u'$ by $-1 - u'$). Since $a_j'' = -e^{2a_j}$, let $z = u - a_j$ on $[s_{j-1}, s_j]$. Assume the bootstrap hypothesis $|z(s)| \le 1$ on $[s_{j-1}, s_j]$. By the mean-value theorem and Lemma 2.1(3),
$$|z''(s)| \le e^{2} e^{2a_j(s)} |z(s)| + e^{2} e^{-2(D + s + a_j(s))} \le C_a e^{-2d|s - T_j|} |z(s)| + C_a e^{-4c_0 L},$$
where $C_a = C_a(n, d, B)$ is independent of $L, K$.

Suppose at the left cell boundary $s_{j-1}$ we have $|z(s_{j-1})| + |z'(s_{j-1})| \le \epsilon_j$. Put $H_j := C_b(1 + S)^2(\epsilon_j + e^{-4c_0 L})$ with $C_b = C_b(n, d, B)$.
- *Incoming half $[s_{j-1}, T_j]$:* Integrating twice from $s_{j-1}$ gives
  $$|z(s)| \le H_j + \int_{s_{j-1}}^s (s - q) C_a e^{-2d(T_j - q)} |z(q)|\,dq \le H_j + \int_{s_{j-1}}^s C_a(T_j - q) e^{-2d(T_j - q)} |z(q)|\,dq.$$
  Because $\int_{-\infty}^{T_j} C_a(T_j - q) e^{-2d(T_j - q)}\,dq = C_a / (4d^2)$ is independent of $L, K$, Gronwall yields $\sup_{[s_{j-1}, T_j]} |z| \le e^{C_a/(4d^2)} H_j$. Integrating the bound for $|z''|$ once from $s_{j-1}$ gives $\sup_{[s_{j-1}, T_j]} |z'| \le C_c H_j$.
- *Outgoing half $[T_j, s_j]$:* Restart at $T_j$ and divide the twice-integrated inequality by $1 + s - T_j$:
  $$\frac{|z(s)|}{1 + s - T_j} \le C_d H_j + \int_{T_j}^s C_a (1 + q - T_j) e^{-2d(q - T_j)} \frac{|z(q)|}{1 + q - T_j}\,dq.$$
  Again $\int_{T_j}^\infty C_a(1 + q - T_j)e^{-2d(q - T_j)}\,dq$ is bounded solely in terms of $(n, d, B)$, so Gronwall gives $|z(s)| + |z'(s)| \le C_e (1 + S) H_j$ on $[T_j, s_j]$.

At $s_0 = 0$, $a_1(0) = \log|Y_0| + O(e^{-2dT_1})$ and $a_1'(0) = r_1 + O(e^{-2dT_1}) = V_0 - 1 + O(e^{-2dT_1})$, so $\epsilon_1 \le C_f e^{-4c_0 L}$. At each interior switch $s_j$, the affine matching identity of Lemma 2.1 holds with tent remainders $O(e^{-2d(s_j - T_j)}) = O(e^{-4c_0 L})$, so $\epsilon_{j+1} \le C_f ((1 + S)^3 \epsilon_j + (1 + S)^3 e^{-4c_0 L})$. Inducting through the fixed finite number $m = 2n - 1$ of cells yields $|z| + |z'| \le C_g (1 + C_* L)^{3m} e^{-4c_0 L} \le 1/2$ for $L \ge L_2(n, d, B)$, closing the bootstrap by continuity. Exponentiating $u = a_j + z$ recovers the active field and $V_{\rm aux}$, while the inactive field satisfies $|W_{\rm aux}| = e^{-D-s-u}$ (odd) or $|Y_{\rm aux}| = e^{-D-s-u}$ (even), bounded by $e^{|z|} e^{-D-s-a_j} \le C_2 e^{-c_0 L}$ by Lemma 2.1(3).

For the $x$-derivative at fixed $s$, differentiate (5) to obtain
$$z_x'' = -(2e^{2u} + 2e^{-2(D+s+u)}) z_x - 2(e^{2u} - e^{2a_j}) a_{j,x} - 2e^{-2(D+s+u)}(D_x + a_{j,x}).$$
By Lemma 2.1(1), $|a_{j,x}| + |D_x| \le C_h(1 + L)$, while $|2e^{2u} + 2e^{-2(D+s+u)}| \le C_h(e^{-2d|s-T_j|} + e^{-4c_0 L})$. The extra $e^{-4c_0 L}$ term adds at most $C_h(1 + S)^2 e^{-4c_0 L} \le 1$ to the Volterra kernel integral. At $s_0 = 0$ and at every moving midpoint $s_j(x)$, the affine matching holds identically in $(s, x)$, so its partial $x$- and $sx$-derivatives match across switches up to $O((1+L)e^{-4c_0 L})$ tent remainders. Repeating the identical two-half Volterra argument for $z_x$ yields $|z_x| + |z_{sx}| \le C_2 e^{-c_0 L}$, which upon exponentiation gives the stated cellwise derivative bound and $|\partial_x U_{\rm aux}| \le C_2(1 + L)$. $\square$

## 3. Cauchy PDE comparison

Fix an intermediate compact interval $I_1$ with $J \Subset I_1 \Subset I$, and set $\rho_0 := \min(\operatorname{dist}(J, \partial I_1), \operatorname{dist}(I_1, \partial I)) > 0$. Shrink $I$ from both endpoints at characteristic speed $t(\tau) = e^{-\tau}$; the total domain-of-dependence loss per side on $[\tau_0, \infty)$ is $\int_{\tau_0}^\infty e^{-\tau}\,d\tau = e^{-\tau_0} < \rho_0/2$ once $\tau_0 \ge K L$ is large. Local well-posedness and continuation while $|U|$ stays bounded follow by diagonalizing the constant symmetric involution $A$ and iterating the characteristic integral equations on short slabs.

### Lemma 3.1 (Uniform PDE comparison on $[0, S]$ with $C'$ independent of $L, K$)

*Hypotheses.* Under the hypotheses of Lemma 2.2, let $U$ solve (1) on the shrinking characteristic domain $I(s) \subset I$ for $s \in [0, S]$.

*Conclusions.* There exist constants $C' = C'(n, d, B) > 0$, $C_3 = C_3(n, d, B) > 0$ (both independent of $L$ and $K$) such that whenever $K$ is chosen satisfying $K > C' C_* + 2$ and $L \ge L_3(n, d, B, K, \rho_0)$, the solution exists on $[0, S] \times I_1$, remains in the ball $|U| \le 2n + 3$, and satisfies
$$|U(s, x) - U_{\rm aux}(s, x)| + t(s)\bigl(|U_x(s, x)| + |U_{xx}(s, x)|\bigr) \le C_3 e^{-\tau_0 + C' S} \le C_3 e^{-2L}. \tag{6}$$

*Proof.* Define $R_0 := 2n + 3$, and let $\Lambda_0 = \Lambda_0(n) > 0$ denote the Lipschitz constant of $F$ and $DF$ on the closed ball $|U| \le R_0$ (depending solely on $n$). Bootstrap $|U(s, x)| \le R_0$ on $[0, S] \times I(s)$. In the characteristic diagonal variables $U_\pm$ (eigenmodes of $A$), differentiating (1) once in $x$ gives a linear source with coefficient bounded by $\Lambda_0$, and differentiating twice adds quadratic terms bounded by $\Lambda_0 |U_x|^2$. Along characteristics inside the domain of dependence (no boundary data enter), Gronwall yields successively
$$\sup_{x \in I(s)} |U_x(s, x)| \le C_a e^{\Lambda_0 s}, \qquad \sup_{x \in I(s)} |U_{xx}(s, x)| \le C_b e^{3\Lambda_0 s},$$
where $C_a, C_b$ depend only on $(n, B)$ from (2) (specifically $X_0 = t_0 P_{0,x}$ has $\|U_x(0)\|_\infty + \|U_{xx}(0)\|_\infty \le C_0(n, B)$).

Now fix $x \in I_1$ and compare $U(s, x)$ with $U_{\rm aux}(s, x)$:
$$\partial_s(U - U_{\rm aux}) = t(s) A U_x + F(U) - F(U_{\rm aux}), \qquad |U(0, x) - U_{\rm aux}(0, x)| = |X_0(x)| \le B e^{-\tau_0}.$$
Since $t(s) = e^{-\tau_0 - s} \le e^{-\tau_0}$ and $|F(U) - F(U_{\rm aux})| \le \Lambda_0 |U - U_{\rm aux}|$, Gronwall at fixed $x$ yields
$$|U(s, x) - U_{\rm aux}(s, x)| \le (B + C_a) e^{-\tau_0 + 2\Lambda_0 s}.$$
Setting $C' := 4\Lambda_0 + 1$ (which depends ONLY on $n$, completely independent of $L$ and $K$) gives (6) for $\tau_0 \ge K L$ and $S = C_* L$ once $K > C' C_* + 2$. Because $|U_{\rm aux}| \le 2n + 1 + C_2 e^{-c_0 L} \le 2n + 2$ by Lemma 2.2, (6) implies $|U| \le 2n + 2 + C_3 e^{-2L} \le 2n + 2.5 < R_0$ for $L \ge L_3(n, d, B, K, \rho_0)$, closing the bootstrap by continuity. Along any causal curve staying in $I_1$, the spatial displacement on $[0, S]$ is at most $e^{-\tau_0}$, so evaluating fields at the terminal spatial coordinate incurs at most $O(e^{-\tau_0 + C' S})$. $\square$

### Lemma 3.2 (Differentiated $C^1$ cellwise comparison and moving-transition scaling)

*Hypotheses.* Under the hypotheses of Lemma 3.1, let $C'_1 := 6\Lambda_0 + 2$ (depending solely on $n$, independent of $L$ and $K$), and require $K > C'_1 C_* + 4$.

*Conclusions.* For $L \ge L_4(n, d, B, K, \rho_0)$, there exists $C_4 = C_4(n, d, B) > 0$ such that on every cell $[s_{j-1}(x), s_j(x)]$ for $x \in I_1$,
$$|\partial_x U(s, x) - \partial_x U_{\rm aux}(s, x)| \le C_4 e^{-\tau_0 + C'_1 S} \le C_4 e^{-4L},$$
and therefore the table of Section 1 holds cellwise in $C^1_x$ with uniform error $O(e^{-c_0 L})$, with $|\partial_x U(s, x)| \le C_4(1 + L)$. Moreover, for fixed profiles and any interior $x_0 \in J$ with $v'(x_0) \ne 0$, viewing cell $j$ in rescaled coordinates $s = T_j(x_0) + \sigma$, $x = x_0 + \eta/L$ gives $C^1$ convergence on compact $(\sigma, \eta)$ sets to the table profile with radius $r_j(x_0)$ and argument
$$r_j(x_0)\sigma - \frac{(2j - 1) v'(x_0)}{r_j(x_0)} \eta,$$
so $V_x/L \to (-1)^{j+1}(2j - 1) v'(x_0)$ at the center (pure phase variation, not a permanent spike or growth of Hubble-normalized $t V_x$).

*Proof.* Differentiating the difference equation in Lemma 3.1 with respect to $x$ at fixed $s$ gives
$$\partial_s(U_x - U_{{\rm aux}, x}) = t(s) A U_{xx} + DF(U)(U_x - U_{{\rm aux}, x}) + \bigl(DF(U) - DF(U_{\rm aux})\bigr) U_{{\rm aux}, x}.$$
At $s = 0$, $|U_x(0, x) - U_{{\rm aux}, x}(0, x)| = |X_{0,x}(x)| \le B e^{-\tau_0}$. On $[0, S]$, Lemma 3.1 bounds $|t(s) A U_{xx}| \le C_3 e^{-\tau_0 + C' S}$ and $|U - U_{\rm aux}| \le C_3 e^{-\tau_0 + C' S}$, while Lemma 2.2 bounds $|U_{{\rm aux}, x}| \le C_2(1 + L)$ and $|DF(U)| \le \Lambda_0$. Applying Gronwall at fixed $x \in I_1$ yields
$$|U_x(s, x) - U_{{\rm aux}, x}(s, x)| \le C_4 (1 + L) e^{-\tau_0 + (C' + \Lambda_0) S} \le C_4 e^{-\tau_0 + C'_1 S}$$
for $C'_1 = 6\Lambda_0 + 2$ (independent of $L, K$). Choosing $K > C'_1 C_* + 4$ makes the right-hand side at most $C_4 e^{-4L}$. Combining with Lemma 2.2 gives the cellwise $C^1$ error bound and the Taylor expansion of $r_j(x)(s - T_j(x))$ via Lemma 2.1(1). $\square$

## 4. Infinite tail, without an exchange of limits

Set $t_* := e^{-\tau_0 - S}$ at the terminal train time $s = S$. Fix $c_1 := \min(c_0, 2) > 0$ (independent of $L, K$).

### Lemma 4.1 (Cutoff, periodic extension, and domain-of-dependence localization at $s = S$)

*Hypotheses.* Under Lemmas 2.2–3.2, fix any $x_* \in J$ and introduce rescaled coordinates $\xi = (x - x_*)/t_*$, $a = s - S \ge 0$.

*Conclusions.* For $L \ge L_5(n, d, B, K, \rho_0)$, the data $U(S, x_* + t_* \xi)$ are defined on $|\xi| \le 4$ and satisfy
$$\|U(S, x_* + t_* \cdot) - (v(x_*), 0, 0, 0)\|_{C^2([-3, 3])} \le C_5 e^{-c_1 L},$$
with $C_5 = C_5(n, d, B)$ independent of $x_* \in J$, $L$, and $K$. Multiplying the difference $U(S, x_* + t_* \xi) - (v(x_*), 0, 0, 0)$ by a fixed smooth cutoff $\chi(\xi)$ ($\chi \equiv 1$ on $|\xi| \le 2$, $\chi \equiv 0$ for $|\xi| \ge 3$) and periodizing on $[-4, 4]$ yields $8$-periodic data $\widetilde U(0, \xi)$ with $\|\widetilde U(0, \cdot) - (v(x_*), 0, 0, 0)\|_{H^2(\mathbb T_8)} \le C_6 e^{-c_1 L}$. Moreover, the $8$-periodic solution $\widetilde U(a, \xi)$ of the rescaled first-order system
$$\partial_a \widetilde U = e^{-a} A \partial_\xi \widetilde U + F(\widetilde U)$$
agrees **identically** with the physical Gowdy solution $U(S + a, x_* + t_* \xi)$ on the infinite causal cylinder $\{|\xi| \le 1,\, a \ge 0\}$ (in particular at $\xi = 0$, i.e. $x = x_*$, for all $a \ge 0$).

*Proof.* On $|\xi| \le 3$, $|x - x_*| \le 3 t_* \le 3 e^{-\tau_0} < \rho_0 / 2$, so $x_* + t_* \xi \in I_1$. At $s = S \ge T_m + 2L$, Lemma 2.2 gives $|U_{\rm aux}(S, x) - (v(x), 0, 0, 0)| \le C_2 e^{-c_0 L}$ and $|v(x) - v(x_*)| \le 3 B t_*$, while Lemma 3.1 bounds $|U - U_{\rm aux}| + t_*(|U_x| + |U_{xx}|) \le C_3 e^{-2L}$. Because $\partial_\xi = t_* \partial_x$ and $\partial_\xi^2 = t_*^2 \partial_x^2$, the $C^2([-3, 3])$ bound follows with $C_5$ independent of $x_*$. Since the rescaled system is symmetric hyperbolic with wave speed $e^{-a}$, the total characteristic travel over all $a \in [0, \infty)$ is $\int_0^\infty e^{-a}\,da = 1$. Hence the backward domain of dependence of $\{|\xi| \le 1,\, a \ge 0\}$ lies strictly inside $\{|\xi| \le 2,\, a = 0\}$, where $\widetilde U(0, \xi) = U(S, x_* + t_* \xi)$ identically. By standard finite-speed domain-of-dependence uniqueness for symmetric hyperbolic systems, $\widetilde U(a, \xi) = U(S + a, x_* + t_* \xi)$ for all $|\xi| \le 1$ and $a \ge 0$; compatibility of $\widetilde U$ with the physical constraint outside $|\xi| \le 2$ is immaterial. $\square$

### Lemma 4.2 (Global periodic $H^2/H^1$ decay and AVTD limit)

*Hypotheses.* Let $\widetilde U(a, \xi)$ be the $8$-periodic solution from Lemma 4.1, and write $Z = \widetilde V - v(x_*)$, $B_1 = (\widetilde X, \widetilde W, \widetilde Y)$.

*Conclusions.* There exist constants $C_7 = C_7(n, d, B) > 0$, $c_2 = c_2(n, d) > 0$ (both independent of $x_* \in J$, $L$, and $K$) such that for all $L \ge L_6(n, d, B, K, \rho_0)$ and all $a \ge 0$,
$$\|(Z, B_1)(a)\|_{H^2(\mathbb T_8)} \le C_7 e^{-c_1 L}, \qquad \|B_1(a)\|_{H^1(\mathbb T_8)} \le C_7 e^{-c_1 L - c_2 a}.$$
Evaluating at $\xi = 0$ via Lemma 4.1 yields a limit $V_\infty(x_*)$ satisfying (4) uniformly over $x_* \in J$ with $c = \min(c_1, c_2) > 0$.

*Proof.* Pair the rescaled system through two $\xi$-derivatives with $(Z, B_1)$ on $\mathbb T_8$. Because $A$ is constant and symmetric, every transport term $\langle e^{-a} A \partial_\xi^{k+1} \widetilde U, \partial_\xi^k \widetilde U \rangle_{L^2(\mathbb T_8)}$ vanishes identically by integration by parts. At $(v(x_*), 0, 0, 0)$, the linear damping rates of $(X, W, Y)$ are $(1, v(x_*), 1 - v(x_*))$, each at least $d > 0$ by (2). Every nonlinear term in $F(v(x_*) + Z, B_1)$ is at least quadratic in $B_1$ (specifically $(W^2 - Y^2, 0, -ZW + XY, ZY - XW)$), so every nonlinear pairing contains at least two factors of $B_1$. By the 1D $H^2(\mathbb T_8)$ Banach-algebra inequality,
$$\tfrac12 \partial_a \|(Z, B_1)\|_{H^2}^2 \le \bigl(-d + C_{\rm alg} \|(Z, B_1)\|_{H^2}\bigr) \|B_1\|_{H^2}^2,$$
where $C_{\rm alg}$ is an absolute constant. Choosing $L_6$ so that $C_{\rm alg} C_6 e^{-c_1 L_6} \le d/2$ makes $\|(Z, B_1)\|_{H^2}$ nonincreasing for all $a \ge 0$, proving global existence and $\|(Z, B_1)(a)\|_{H^2} \le C_6 e^{-c_1 L}$.

Next pair only the $B_1$ equations in $H^1(\mathbb T_8)$: the $W, Y$ transport cancels by symmetry, and the sole forcing from $Z$ is $e^{-a} Z_\xi$ in the $X$-equation, whose $H^1$ norm is at most $e^{-a}\|Z\|_{H^2} \le C_6 e^{-a - c_1 L}$. Thus the upper right derivative satisfies
$$\partial_a \|B_1\|_{H^1} \le -\frac{d}{2} \|B_1\|_{H^1} + C_6 e^{-a - c_1 L}.$$
Integrating gives $\|B_1(a)\|_{H^1} \le C_7 e^{-c_1 L - c_2 a}$ with $c_2 = \min(d/2, 1/2)$ (independent of $x_*, L, K$). Sobolev embedding $H^1(\mathbb T_8) \hookrightarrow L^\infty(\mathbb T_8)$ bounds $|(X, W, Y)(S+a, x_*)| + t(S+a)|U_x(S+a, x_*)|$ (using $t\partial_x = e^{-a}\partial_\xi$ and $\|Z_\xi\|_{L^\infty} \le \|Z\|_{H^2}$), and integrating $V_a = e^{-a} X_\xi + W^2 - Y^2$ from $a$ to $\infty$ yields $V_\infty(x_*)$ and (4) uniformly over $x_* \in J$. In particular $P = V_\infty \tau + O(1)$, $Q$ converges, and $\lambda = -V_\infty^2 \tau + O(1)$ at fixed data. $\square$

## 5. Geometric content

In the orthonormal spatial coframe proportional to $(dx,dy+Qdz,dz)$ the expansion endomorphism $\frac1{2N}g_{sp}^{-1}\partial_\tau g_{sp}$ has matrix
$$
\frac1{4N}\begin{pmatrix}1-E&0&0\\0&2(V-1)&2W\\0&2W&-2(1+V)\end{pmatrix}.
$$
Thus the absolute mean expansion divided by three is $H=(3+E)/(12N)$. The spatial coframe exterior derivatives have nonzero possible coefficients $X/(2N),Y/N,-X/(2N)$ in $d\theta^2,d\theta^3$ respectively on planes $12,13,13$. In particular $|[e_1,e_3]^2|/H=12|Y|/(3+E)$ and the spatial scalar curvature is $-(X^2+Y^2)/(2N^2)$. Dropping the spatial wall itself therefore fails by order one at every odd center, even though the transport of normalized variables is negligible.

At a plateau of signed velocity $p$, divide by the trace to obtain
$$
k(p)=\frac{(p^2-1,2(1-p),2(1+p))}{3+p^2}.
$$
The sum and squared norm are one. At an odd wall $p>1$ becomes $2-p$; exactly
$$
k(2-p)=\frac{(k_1+2k_2,-k_2,k_3+2k_2)}{1+2k_2}.
$$
At an even wall $p\mapsto-p$ merely swaps directions 2 and 3; $V^2+W^2$ is constant in that model. These are identities for the shadow profiles, with exponentially small errors for the PDE at the sampled plateaus. On $(0,1)$ the unique negative exponent $k_1$ is strictly increasing.

Finally $N$ decays at least as $e^{-3\tau/4}$ up to a fixed factor, giving finite remaining normal time and crushing slices. To check curvature, in the tail the spatial connection divided by $H$ tends to zero by the coframe formulas. Its spatial derivatives divided by $H^2$ do too, by (4) and $t\partial_x\log N=-M/2$. The same derivative estimate applies to the expansion matrix. Gauss and Codazzi therefore give, in units of $(3H)^2$, limiting spatial sectional components $k_i k_j$ and zero one-normal components, with all spatial off-diagonals zero. Vacuum contraction gives electric diagonal $k_i(1-k_i)$. Thus the Kretschmann scalar divided by $(3H)^4$ tends to $4\sum_{i<j}k_i^2k_j^2+4\sum_i k_i^2(1-k_i)^2>0$ for $k=k(V_\infty)$. This is a spacelike singular end in the areal diagram, not a coordinate wall. No assertion about spike cores, genericity, or infinitely many transitions follows.

## 6. Exact local check, separate from the existence proof

Let $u=a\tau+bx$, $C=\log(2\cosh u)$. An explicit local unpolarized test is
$$
P=\tau-C,\quad Q=2ax-bt^2,\quad
\lambda=-a^2\tau+b^2t^2/2-2abx+2C-\tau.
$$
Indeed $(V,X,W,Y)=(1-a\tanh u,-bt\tanh u,bt\operatorname{sech}u,a\operatorname{sech}u)$, giving (1) by differentiation. For $0<a<1$, $b\ne0$, the negative spatial curvature in Hubble units varies with $x$ and the high-to-low velocity change has the odd-wall sign. This elementary transformed solution is neither a novelty claim nor the justification for multiple bounces.
