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

First drop $t A U_x$ and start with the same $(V,W,Y)$ but $X=0$. This is an auxiliary flow, not a homogeneous spacetime ansatz. It stays bounded since $(V^2+W^2+Y^2)'=-2Y^2$. Signs persist and $|WY|=e^{-D-s}$. On odd cells let $u=\log|Y|$, on even cells $u=\log|W|$. Respectively $u'=V-1,-V$ and in either case
$$
u''=-e^{2u}+e^{-2(D+s+u)}.                               \tag{5}
$$
Switching cells replaces $u$ by $-D-s-u$. Define $a_j=\log(r_j\operatorname{sech} h)$. It solves $a_j''=-e^{2a_j}$ and differs from $b_j-r_j|s-T_j|$ in value and first derivative by $O(e^{-2|h|})$ away from the center. At the first left endpoint the errors in $(u,u')$ are exponentially small. At a midpoint the switched outgoing affine function equals the next incoming affine function, slopes included, precisely by (3). Indeed $r_{j+1}=r_j-1$, and $T_{j+1}-T_j=(D+b_j+b_{j+1}+T_j)/r_{j+1}$. This also proves the asserted gap bounds by finite induction.

Throughout each cell $-D-s-a_j\le-cL$: replace $a_j$ by the affine tent at bounded cost. The resulting convex function has maximum at an endpoint. At interior endpoints use the matching just proved, at zero use $\log|W_0|$, and on the last outgoing segment use $r_m<1$.

Here is the error propagation detail important on long gaps. Bootstrap $|z|=|u-a_j|\le1$. Then
$$
|z''|\le C e^{-2d|s-T_j|}|z|+C e^{-cL}.
$$
If left Cauchy errors are $\epsilon$, put $H=C(1+S)^2(\epsilon+e^{-cL})$. On the incoming half integrate twice and use $s-q\le T_j-q$ in the Volterra integral over earlier $q$. Gronwall with kernel $C(T_j-q)e^{-2d(T_j-q)}$ gives $|z|\lesssim H$, and one integration gives the same for $|z'|$. On the outgoing half restart at the center and divide the twice integrated inequality by $1+s-T_j$. The kernel for $|z(q)|/(1+q-T_j)$ is bounded by $C(1+q-T_j)e^{-2d(q-T_j)}$, again integrable uniformly. Thus $|z|+|z'|\lesssim (1+S)H$. Polynomial loss preserves exponential smallness through finitely many switches, closing the bootstrap. Exponentiating and using the product proves the table for the auxiliary flow. In particular no assumption of a fresh seed after each reflection is needed.

## 3. Cauchy PDE comparison

Use an intermediate compact interval containing $J$ in its interior and contained in $I$. Shrink $I$ from both ends at speed $t$; the total loss per side is at most $e^{-\tau_0}$. Standard local existence here also follows directly by diagonalizing the constant symmetric involution $A$ and iterating the characteristic integral equations on short slabs: on a bounded ball the polynomial source is Lipschitz, and differentiated equations continue as long as $U$ stays bounded. All suprema below are on the shrinking intervals, so no boundary data enter.

Bootstrap $|U|\le 2n+3$ up to $S$. In characteristic components, one spatial differentiation gives a bounded linear source coefficient and two give in addition $O(|U_x|^2)$. Gronwall successively yields $\|U_x\|_\infty+\|U_{xx}\|_\infty\le C e^{Cs}$, using (2). At fixed $x$ compare with §2: initial error $O(e^{-\tau_0})$, forcing bounded by $C e^{-\tau_0+Cs}$, Lipschitz coefficient bounded solely in terms of $n$. Thus
$$
|U-U_{\rm aux}|+t(|U_x|+|U_{xx}|)\le C e^{-\tau_0+C' S}.
$$
Choose $K>C'C_*+2$. The auxiliary energy bound closes the bootstrap by continuity. This is the scale restriction: no long-time Gronwall estimate uniform in $n$ or at fixed starting area is implicit. Along any causal curve staying in the patch the change from evaluating the fields at its terminal spatial coordinate is also exponentially small, since the remaining coordinate travel is at most $t$.

### 3a. Spatial resolution of the moving transitions

In fact the table has exponentially small errors also after one $x$ derivative at fixed time, interpreted cellwise. For the PDE comparison differentiate the difference equation: the additional terms are $t A U_{xx}$ and $(DF(U)-DF(U_{\rm aux}))\partial_x U_{\rm aux}$. The latter derivative is bounded by $Ce^{Cs}$ from the variational equation. Increase $K$ once to absorb the resulting Gronwall factor.

For the auxiliary flow, $r_j T_j=(2j-1)L+O_{C^2}(1)$ follows by telescoping (3); in particular $a_{j,x}=O(1+L)$. Differentiate the equation for $z$ at fixed $s$. The coefficient of $z_x$ is $-2e^{2u}-2e^{-2(D+s+u)}$, bounded in absolute value by $Ce^{-2d|s-T_j|}+Ce^{-cL}$. The forcing is
$$
-2(e^{2u}-e^{2a_j})a_{j,x}-2e^{-2(D+s+u)}(D_x+a_{j,x}),
$$
exponentially small. The same Volterra proof works since the added kernel has integral at most $C(1+S)^2e^{-cL}$. At zero the differentiated incoming tent matches exactly, and at each moving interface the two affine matching identities hold as identities in $(s,x)$, so their **partial** derivatives match without differentiating an endpoint evaluation. Tent remainders and their $x,sx$ derivatives there are exponentially small by the explicit formula. This propagates the estimate for $z_x,z_{sx}$, and exponentiating gives the claim including the inactive field. In particular $|U_x|\lesssim 1+L$ through the train.

For fixed profiles and $x_0$ interior with $v'(x_0)\ne0$, view cell $j$ at $s=T_j(x_0)+\sigma$, $x=x_0+\eta/L$. On compact $(\sigma,\eta)$ sets the table converges in $C^1$ to the same profile with radius $r_j(x_0)$ and argument
$$
r_j(x_0)\sigma-\frac{(2j-1)v'(x_0)}{r_j(x_0)}\eta.
$$
Indeed this follows by Taylor expansion of $r_j s-r_j T_j$; time derivatives follow from (1). Consequently $V_x/L$ at that center tends to $(-1)^{j+1}(2j-1)v'(x_0)$. These $L^{-1}$ coordinate layers are phase variation, **not** permanent spikes or growth of the Hubble-normalized derivative of $V$.

## 4. Infinite tail, without an exchange of limits

At $s=S$ write $t_*=e^{-\tau_0-S}$. For each $x_*\in J$ use $\xi=(x-x_*)/t_*$, $a=s-S$. On $|\xi|\le3$ the data differ from $(v(x_*),0,0,0)$ by $O(e^{-cL})$ in $C^2$ by §3 and the table. Cut off this difference smoothly outside $|\xi|\le2$ to zero by 3 and periodize on length 8. This is an auxiliary first-order extension only; speed $e^{-a}$ has total integral one, so compatibility outside the cone is immaterial.

Let $Z=V-v(x_*)$, $B_1=(X,W,Y)$, and use periodic $H^2$. Pair the system through two derivatives with $(Z,B_1)$. Transport cancels by symmetry. The linear damping coefficients are $1,v(x_*),1-v(x_*)$. Every nonlinear pairing contains at least two damped factors, so by the one-dimensional $H^2$ algebra inequality
$$
\tfrac12\partial_a\|(Z,B_1)\|_{H^2}^2\le(-d+C\|(Z,B_1)\|_{H^2})\|B_1\|_{H^2}^2.
$$
This gives global smallness. Pair just the damped equations in $H^1$: the $W,Y$ transport cancels and the only external forcing is $e^{-a}Z_\xi$ in the $X$ equation. Thus $\partial_a\|B_1\|_{H^1}\le-(d/2)\|B_1\|_{H^1}+Ce^{-a-cL}$ (upper derivative at zero). Sobolev embedding and integration of $V_a=e^{-a}X_\xi+W^2-Y^2$ give (4), since $t\partial_x=e^{-a}\partial_\xi$. Uniformity in $x_*$ gives the asserted patch. In particular $P=V_\infty\tau+O(1)$, $Q$ converges, and $\lambda=-V_\infty^2\tau+O(1)$ at fixed data.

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
