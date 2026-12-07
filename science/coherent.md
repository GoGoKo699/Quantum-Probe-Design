# Optimal coherent probe design

The [detector model](README.md) fixes the unknown signal direction $`v`$, the known reference $`|0\rangle`$, and the training state $`|w_v\rangle`$. The difference of the two click effects is particularly simple,

```math
X_v=G_+(v)-G_-(v)
=|0\rangle\langle v|+|v\rangle\langle0|.
```

For a prepared probe $`\rho`$, guessing plus on a click gives contrast $`\operatorname{Tr}(X_v\rho)`$. Maximizing this signed coherence will suffice, even though the learner can use an idler and a general final measurement.

## Converse for any one-call strategy

Fix the learner's entire strategy and let $`M_s(v)`$ denote the effect on the training register for the event “guess plus” when the device has sign $`s`$. Such an effect exists by linearity and positivity of the composed preparation, interrogation and decision procedure. Write $`B_v=M_+(v)-M_-(v)`$. Both effects lie between zero and the identity, so $`-I\le B_v\le I`$. Changing $`v`$ to $`-v`$ exchanges the two devices and gives $`B_{-v}=-B_v`$.

Let $`\tau_v=(|w_v\rangle\langle w_v|)^{\otimes n}`$. Equal sign priors give $`\gamma(v)=\operatorname{Tr}(B_v\tau_v)`$. Averaging this identity over the pair of directions bounds their mean contrast by

```math
\frac12\operatorname{Tr}\!\big[B_v(\tau_v-\tau_{-v})\big]
\le\frac12\|\tau_v-\tau_{-v}\|_1.
```

The one-copy overlap is $`1-2p`$. The trace distance of the two pure training states is therefore $`\sqrt{1-(1-2p)^{2n}}`$. The bound applies to any reference system, instrument and final decoding rule. In particular it bounds worst-direction performance.

## A covariant transformation that attains the bound

In each specimen the reference and signal spaces are orthogonal. Group the $`n`$-copy expansion by the number $`k`$ of signal factors. Within a given group the occupied sites occur in an equal superposition and the occupied factors all contain $`v`$. A fixed change of representation gives

```math
|w_v\rangle^{\otimes n}\ \longleftrightarrow\
\bigoplus_{k=0}^{n}\sqrt{b_k}\,|v^k\rangle ,
\qquad |v^k\rangle=|v\rangle^{\otimes k}.
```

Here $`b_k=\binom nkp^k(1-p)^{n-k}`$. Sector $`k`$ is $`\mathrm{Sym}^k(V)`$, and sector zero is a scalar. The change of representation keeps coherence between sectors. A measurement of $`k`$ would erase the relative phase needed by the experiment.

Use a probe and an environment $`R`$ with distinct number sectors. For each $`k`$ choose nonnegative real amplitudes $`a_k,c_k`$ whose squares sum to one. The operation on sector $`k`$ is

```math
|v^k\rangle\longmapsto
a_k|0\rangle|v^k\rangle_R+
c_k|v\rangle|v^{k-1}\rangle_R .
```

The $`k=0`$ map uses only the first term. The second term for $`k\ge1`$ is the canonical isometric inclusion of a symmetric tensor into one factor and the remaining symmetric factors. Thus it is linear on the entire sector. The two branches occupy orthogonal probe subspaces. Distinct input sectors have distinct total signal counts in probe and environment, so their images are orthogonal. These facts define a single isometry valid for every $`v`$, with an arbitrary physical extension off the promised input space.

After discarding $`R`$, the reference amplitude from sector $`k`$ can interfere with the signal amplitude from sector $`k+1`$. The retained environment vector in both branches is $`|v^k\rangle_R`$. The resulting probe has contrast

```math
2\sum_{k=0}^{n-1}\sqrt{b_k b_{k+1}}\,a_kc_{k+1}.
```

### Choosing the amplitudes

Let $`e`$ and $`o`$ be the total binomial probability on even and odd $`k`$. Both are positive for $`n\ge1`$ and $`0\lt p\lt 1`$. Couple the conditional even and odd distributions so that the two selected counts differ by exactly one.

For a proof, write the even count as $`2I`$ and the odd count as $`2J+1`$. The binomial adjacent ratios $`b_{k+1}/b_k`$ decrease with $`k`$. Consequently the ratios of the probabilities of $`J=i`$ and $`I=i`$ decrease with $`i`$. Normalization then gives $`F_J(i)\ge F_I(i)`$, since the difference of the two probability mass functions changes sign at most once from positive to negative. Comparing the probabilities of $`I=i`$ and $`J+1=i`$ in the same way gives $`F_I(i)\ge F_J(i-1)`$. Values beyond either support carry zero mass. Drawing both integer variables at the same uniform quantile gives $`J\le I\le J+1`$, as required.

Let $`h_k`$ denote the joint probability of edge $`(k,k+1)`$ in this coupling. Set $`h_{-1}=h_n=0`$ and $`m_k=e`$ on even indices, $`m_k=o`$ on odd indices. The two incident edge masses at vertex $`k`$ sum to $`b_k/m_k`$. Choose the squared amplitudes by

```math
b_k a_k^2=m_k h_k,\qquad
b_k c_k^2=m_k h_{k-1}.
```

These amplitudes are normalized, with $`c_0=a_n=0`$. The contribution to the contrast from edge $`k`$ is $`2\sqrt{eo}\,h_k`$. All edge masses sum to one. The binomial generating function gives $`e-o=(1-2p)^n`$, and hence

```math
\gamma_{\rm Q}=2\sqrt{eo}=\sqrt{1-(1-2p)^{2n}}.
```

The same probe construction and click rule reach this value for every direction. At $`n=1`$ the isometry simply forwards the specimen, giving contrast $`2\sqrt{p(1-p)}`$. At $`p=1/2`$ a single specimen is already the perfectly discriminating probe.

## A simpler filter

For $`0\lt p\le1/2`$, use a two-outcome filter on one specimen. Its success operator is

```math
K=\sqrt{\frac p{1-p}}\,|0\rangle\langle0|+\Pi_V .
```

It attenuates the reference while transmitting every signal mode equally. The success probability is $`2p`$, and the successful normalized state is $`|g_{+,v}\rangle`$. For successive independent specimens, keep the first success as illumination. If all $`n`$ trials fail, send the reference state and guess fairly. This uses at most one buffer for the successful probe, charges all allotted specimens, and gives

```math
P_{\rm filter}=1-\frac12(1-2p)^n .
```

The probability includes both filter outcomes. Its exponent differs from the exact optimum, which can exploit interference across all $`n`$ calibration specimens. The filter still has the same order of specimen cost in the weak-signal, high-accuracy regime. See the [resource laws](controls.md).
