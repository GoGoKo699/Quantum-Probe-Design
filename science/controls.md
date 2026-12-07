# Controls, specimen costs and scope

The two optima in the [model](README.md) compare different ways to retain the same calibration. A separate control gives the final decoder perfect knowledge and asks how far it can compensate for a fixed input.

## Choosing the input before calibration

Fix the **joint** probe and idler independently of calibration. After interrogation, reveal the exact direction $`v`$ to the decoder. This timing rules out storing information about $`v`$ in probe-idler correlations while keeping the probe marginal fixed. The decoder may choose a different final measurement for every direction.

Purify any input by enlarging the idler and write the resulting vector as

```math
|0\rangle|a\rangle+\sum_{i=1}^{d}|i\rangle|b_i\rangle .
```

Put $`t=\|a\|^2`$ and $`b_v=\sum_i\overline{v_i}b_i`$, so $`\sum_i\|b_i\|^2=1-t`$. The difference of the subnormalized click outputs on the idler is $`T_v=|a\rangle\langle b_v|+|b_v\rangle\langle a|`$. Silence gives the negative operator. Optimal decoding with the revealed direction gives contrast $`\|T_v\|_1\le 2\|a\|\|b_v\|`$. Uniform directions satisfy $`\mathbb E\|b_v\|^2=(1-t)/d`$. Cauchy–Schwarz gives

```math
\mathbb E_v\|T_v\|_1\le
2\sqrt{\frac{t(1-t)}d}\le\frac1{\sqrt d}.
```

This average bounds worst-direction performance for any fixed probe. A single prior-independent input attains the bound at every $`v`$. Choose mutually orthogonal idler labels for all $`d+1`$ modes, put probability $`1/2`$ on the reference and $`1/(2d)`$ on each signal mode. Then $`a\perp b_v`$ and $`\|b_v\|^2=1/(2d)`$. The two nonzero eigenvalues of $`T_v`$ are $`\pm\|a\|\|b_v\|`$. The optimal prior-free worst-direction success is therefore

```math
P_{\rm fixed}=\frac12\left(1+\frac1{\sqrt d}\right).
```

For $`d=64`$ this is 56.25%, even with exact information at decoding. The comparison locates a cost of committing to the experimental input before seeing calibration.

## How many specimens buy a specified success?

Take $`0\lt p\le1/4`$, $`d\ge2`$, and target success $`1-\epsilon`$ with $`0\lt \epsilon\le1/8`$. The exact coherent law gives the minimum integer

```math
n_{\rm Q}=\left\lceil
\frac{\log[1/(4\epsilon(1-\epsilon))]}
{-2\log(1-2p)}
\right\rceil .
```

Thus $`n_{\rm Q}=\Theta(p^{-1}\log(1/\epsilon))`$. The [one-specimen filter](coherent.md) has the same order under these conditions.

To bound the [classical benchmark](classical.md) below in copy count, let $`u`$ be a signed-vector estimate with mean score $`\gamma`$. The same measurement-and-estimation rule has mean ray fidelity at least $`\gamma^2`$, since $`\mathbb E|\langle u|v\rangle|^2\ge(\mathbb E\operatorname{Re}\langle u|v\rangle)^2`$. Ray fidelity is invariant under a global phase of $`v`$. We may therefore average that phase *for this auxiliary score*. This dephases the training state in its signal count. Supplying the count $`K\sim\mathrm{Bin}(n,p)`$ leaves $`K`$ copies of the unknown ray in dimension $`d`$.

For $`K=k`$ copies, optimal mean ray fidelity is $`(k+1)/(k+d)`$, including the value $`1/d`$ at $`k=0`$. One way to see the bound is to pair each POVM element with a guessed direction $`u`$. The corresponding Haar-weighted input operator is the compression of $`\Pi_{k+1}/D_{k+1}`$ with $`|u\rangle`$ on its last factor, with norm at most $`1/D_{k+1}`$. The traces of the POVM elements sum to $`D_k`$. The covariant rank-one measurement attains $`D_k/D_{k+1}=(k+1)/(k+d)`$. This is the usual pure-state estimation benchmark. [Hayashi, Hashimoto and Horibe (2005)](https://doi.org/10.1103/PhysRevA.72.032325)

Concavity now bounds the signed contrast by

```math
\gamma^2\le\mathbb E\frac{K+1}{K+d}
\le\frac{np+1}{np+d}.
```

To attain $`1-\epsilon`$, put $`\gamma\ge1-2\epsilon`$. Rearranging gives $`np\ge(d\gamma^2-1)/(1-\gamma^2)`$. In the stated range $`d\gamma^2-1\ge d/16`$ and $`1-\gamma^2\le4\epsilon`$, so $`n\ge d/(64p\epsilon)`$.

For a matching upper bound, apply the reference attenuation filter to every specimen. Its $`L\sim\mathrm{Bin}(n,2p)`$ successes are copies of $`g=g_{+,v}`$. Within the training stage, use the covariant Haar pure-state estimator on these $`L`$ copies in the full dimension $`d+1`$. Retain the estimated direction classically, then prepare that estimated state to probe the detector.

The Haar moment gives the mean estimated projector for any fixed $`g`$,

```math
\frac{I+L|g\rangle\langle g|}{L+d+1}.
```

This includes random guessing when $`L=0`$. Since $`\operatorname{Tr}X_v=0`$ and $`\langle g|X_v|g\rangle=1`$, the conditional contrast is $`L/(L+d+1)`$. The resulting unconditional error obeys

```math
1-P\le\frac{d+1}{2}\mathbb E\frac1{L+1}
\le\frac{d+1}{4p(n+1)} .
```

The last inequality uses the binomial identity $`\mathbb E[1/(L+1)]=[1-(1-2p)^{n+1}]/[2p(n+1)]`$. Thus the classical specimen complexity is $`\Theta(d/(p\epsilon))`$, uniformly in the stated range. This counts prepared calibration specimens. It does not assert a corresponding gate count, apparatus lifetime, noise tolerance, or running time.

## Detector balance and phase drift

For a known $`r\in[0,1]`$, replace the balanced detector vectors by

```math
|g^{(r)}_{s,v}\rangle
=\sqrt{1-r}\,|0\rangle+s\sqrt r\,|v\rangle .
```

Their click-effect difference is $`2\sqrt{r(1-r)}X_v`$. Silence has the opposite difference. With a single detector call, each signed decision contrast is linear in the channel difference, even when an idler and general decoding are allowed. Both optimal contrasts and the fixed-illumination contrast are therefore multiplied by $`2\sqrt{r(1-r)}`$. At the endpoints the two detectors are identical. Taking $`r=1/2`$ gives unit known-direction contrast for any calibration weight $`p`$. If the device itself has $`r=p\ll1`$, its achievable absolute success is much closer to chance.

Suppose instead that interrogation replaces $`v`$ by $`e^{i\phi}v`$, where the unobserved phase shift is independent of the direction, calibration, sign and learner, and has a known distribution. In the mean channel difference the coefficient of $`|v\rangle\langle0|`$ acquires the factor $`z=\mathbb E e^{i\phi}`$ and its adjoint acquires the conjugate factor. A known relative phase offset can be incorporated in probe preparation, leaving the multiplicative contrast loss $`|z|`$ for both optimal strategies. A uniform independent drift gives zero contrast. This analysis concerns the phase linking calibration to the device in its single interrogation.

The model supplies physical copies and an aligned reference. An unknown preparation circuit and its inverse would constitute a different access model. The two endpoints of the storage comparison allow either arbitrary quantum retention or an unlimited classical record.
