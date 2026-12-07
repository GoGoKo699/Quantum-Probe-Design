# Optimal use of a classical calibration record

In the [one-call experiment](README.md), a measurement on the joint calibration specimens can have arbitrarily many outcomes and unlimited classical precision. The later stage can prepare a fresh entangled probe and idler, query the detector, and choose its decision measurement using the record. We determine the optimum over this full class.

## Which classical information matters?

Give the unknown complex unit vector $`v`$ its uniform prior, including relative phase. For an outcome $`x`$ let $`m_x=\mathbb E[v\mid x]`$. The same outcome law holds under both signs, since the training source is identical. The difference between the posterior-averaged click effects is

```math
X_{m_x}=|0\rangle\langle m_x|+|m_x\rangle\langle0|.
```

For any fresh probe-idler state $`\rho`$, the differences of the two subnormalized idler states are $`T`$ on a click and $`-T`$ on silence, where

```math
T=\operatorname{Tr}_{\rm probe}[(X_{m_x}\otimes I)\rho].
```

The optimal conditional contrast is the trace distance of the two output states. The two classical blocks give $`\|T\|_1`$. By trace-norm duality, testing $`T`$ against any Hermitian contraction on the idler gives an expectation of $`X_{m_x}`$ tensored with that contraction. Its magnitude is at most $`\|X_{m_x}\|_\infty=\|m_x\|`$. If $`m_x\ne0`$, the balanced probe $`(|0\rangle+|u_x\rangle)/\sqrt2`$ with $`u_x=m_x/\|m_x\|`$ attains the bound with a click-only decision. If $`m_x=0`$, each strategy has zero conditional contrast.

Thus classical optimization is precisely the estimation problem with score $`\operatorname{Re}\langle u|v\rangle`$ for a reported complex unit vector $`u`$. Maximizing its conditional expectation gives $`\|m_x\|`$. The phase relative to the reference affects this score. Estimating a ray with high fidelity can still leave the sign of the interference unspecified.

## The exact finite-sample score

Decompose the training representation into the orthogonal spaces $`H_k=\mathrm{Sym}^k(V)`$ as in the [coherent construction](coherent.md). Their dimensions are $`D_k=\binom{d+k-1}{k}`$, with $`D_0=1`$. The summands are inequivalent irreducible representations of $`U(d)`$. Their distinct central phases follow from the signal counts $`k`$.

Averaging any measurement-and-estimation strategy over $`U(d)`$ preserves its uniform score. Its covariant version is described by a positive seed $`\Omega`$ at a reference unit vector $`u_0`$, whose orbit supplies the measurement effects. One can work on the full unitary group, or average the seed over the stabilizer of $`u_0`$ to obtain effects indexed by the sphere. Schur's lemma gives the normalization condition $`\operatorname{Tr}\Omega_{kk}=D_k`$ for each diagonal block.

Compute the mean score with the reported estimate fixed to $`u_0`$, integrating the unknown $`v`$ against uniform measure. The central phase average leaves only pairs of sectors $`k,k+1`$. With $`\Pi_{k+1}`$ the projection onto $`H_{k+1}`$, the Haar moment is

```math
\int |v^{k+1}\rangle\langle v^{k+1}|\,dv
=\Pi_{k+1}/D_{k+1}.
```

Multiplying this identity on the right by $`|u_0\rangle\otimes I_{H_k}`$ gives the adjacent block for the conjugate linear score. The real part in the score contributes one half, so the corresponding operator is

```math
A_k=\frac{\Pi_{k+1}(|u_0\rangle\otimes I_{H_k})}
{2D_{k+1}} .
```

The norm of $`A_k`$ is $`1/(2D_{k+1})`$, attained on $`|u_0^k\rangle`$. The positivity of $`\Omega`$ gives

```math
\|\Omega_{k,k+1}\|_1\le
\sqrt{\operatorname{Tr}\Omega_{kk}\,
       \operatorname{Tr}\Omega_{k+1,k+1}} .
```

Indeed the off-diagonal block is a product of the corresponding two block rows of $`\sqrt\Omega`$, one adjointed, and the trace norm of such a product is bounded by the product of their Hilbert-Schmidt norms. Including the training amplitudes and the adjoint score block, the $`k,k+1`$ contribution is at most $`\sqrt{b_kb_{k+1}}\sqrt{D_k/D_{k+1}}`$.

All these bounds can be saturated in a single measurement. For a unit-vector outcome $`u`$, let

```math
|\eta_u\rangle=\bigoplus_{k=0}^n\sqrt{D_k}\,|u^k\rangle .
```

Use the operator-valued density $`|\eta_u\rangle\langle\eta_u|\,du`$. Each diagonal block integrates to its identity by the Haar moment, and the unequal-sector blocks integrate to zero by phase invariance. Each adjacent pair aligns with the maximizing vectors of $`A_k`$. Preparing the balanced probe for the measured $`u`$ therefore gives exact optimum

```math
\gamma_{\rm C}=
\sum_{k=0}^{n-1}\sqrt{b_kb_{k+1}}\,
\sqrt{\frac{k+1}{d+k}} .
```

The construction is covariant, so its performance is identical at every $`v`$. Every uniform-prior upper bound is also a worst-direction upper bound.

The adjacent binomial ratio gives an equivalent scalar expectation useful for numerical verification,

```math
\gamma_{\rm C}=\mathbb E\sqrt{
\frac{p(n-K)}{(1-p)(d+K)}} ,
\qquad K\sim\mathrm{Bin}(n,p).
```

At one specimen the result is $`\sqrt{p(1-p)/d}`$. The [specimen laws](controls.md) quantify how rapidly the classical optimum approaches unit contrast as the budget grows.
