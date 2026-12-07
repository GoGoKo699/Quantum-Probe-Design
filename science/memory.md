# How much quantum memory must survive calibration?

Between the last calibration specimen and the opportunity to select the illumination, allow a coherent system of at most $`D`$ levels and an unlimited classical transcript. Temporary quantum work at either end is free. Every training-dependent quantum carrier, including a pending probe or a share of entanglement connecting the two stages, counts across the interval. Count fixed-width qubits by rounding the base-two logarithm of the level count up. Write $`\gamma_D`$ for twice worst-direction sign success minus one. [Detector model](README.md) · [Exact results at one specimen and at the optimum](exact-memory.md)

## Six retained qubits in the 64-mode experiment

With four specimens, signal weight 1/16 and 64 signal modes, 90% correct means contrast at least 0.8. The converse below requires at least 41 coherent levels. An explicit code using 64 levels achieves about 90.19% success. Thus **six qubits are necessary and sufficient**. To reach the unrestricted optimum of 90.5090% itself, the [exact-ceiling theorem](exact-memory.md) requires 65 levels, or seven qubits. These statements count memory across the interval. The collective operation on the four input specimens can use more working space.

## Any one-call strategy can output an ordinary probe

Let $`X_v`$ be the difference of the click effects. On the retained idler, let $`A`$ and $`B`$ be the final effects for guessing plus on a click and on silence. Given a joint probe-idler state $`\rho`$, its signed contrast between the hypotheses is

```math
\operatorname{Tr}[(X_v\otimes C)\rho],\qquad C=A-B,\qquad -I\preceq C\preceq I .
```

Measure the idler before the call with effects $`(I+C)/2`$ and $`(I-C)/2`$. On the second result, reverse the relative phase between reference and signal in the prepared probe. This known unitary changes the sign of $`X_v`$ for every direction. Discard the idler and guess plus on a click. Linearity gives exactly the former contrast. This uses the binary classical-only detector output and equal sign priors. The construction can depend on flags already held by the learner.

After this reduction, the complete calibration-to-probe channel has a Kraus representation with each operator of rank at most $`D`$. Indeed, expand the encoder into its flagged Kraus operators and expand each conditioned decoder. Each product factors through the transmitted space. Conversely, if a trace-preserving map has such a representation, a flagged encoder can compress each Kraus image isometrically into $`D`$ levels and the decoder can restore it. Shared input-independent randomness is covered by refining the flags.

## A converse from estimating a subspace

For one of these refined outcomes $`x`$, the output of the Kraus operator lies in a fixed subspace $`S_x`$ of dimension at most $`D`$. Project $`S_x`$ into the signal space and call its image $`W_x`$. The norm of $`X_v`$ on the larger space spanned by the reference and $`W_x`$ is $`\|\Pi_{W_x}v\|`$. A classical observer could get the flag alone by carrying out the Kraus instrument and discarding its output. Therefore, for a uniform direction including its phase,

```math
\gamma_D^2 \ \leq\ \mathbb E\,\langle v|\Pi_{W_x}|v\rangle .
```

The right-hand side scores the **subspace**, so averaging the unknown global signal phase removes the coherence between different signal counts. One may reveal the count $`K`$ to the subspace estimator. It is binomial with parameters $`n,p`$ and leaves $`K`$ copies of the unknown signal ray. From $`k`$ identical pure copies in $`d`$ dimensions an estimator specifying a rank-$`r`$ subspace achieves mean captured squared norm at most $`(k+r)/(k+d)`$, for $`1\leq r\leq d`$.

To see the latter bound, let $`E`$ be an outcome effect on the symmetric space of $`k`$ copies. For $`k\geq1`$ the posterior mean of the unknown pure projector is $`(I+k\sigma_E)/(d+k)`$, where $`\sigma_E`$ is the one-system marginal of $`E/\operatorname{Tr}E`$. This follows by contracting the symmetric Haar moment of $`k+1`$ copies against $`E`$. Taking its trace against any rank-$`r`$ projector proves the bound. For zero copies the mean is $`r/d`$. The rank-one covariant estimation measurement and a subspace containing its estimated ray saturate the separate estimation bound. This need not saturate the probe-design bound.

By concavity in the signal count, for $`1\leq D\leq d`$,

```math
\gamma_D^2 \leq \frac{np+D}{np+d}.
```

In particular, if $`np=o(d)`$, any fixed positive contrast needs a number of coherent levels proportional to $`d`$. The unrestricted protocol already fits in $`d+1`$ levels by synthesizing the final probe before the memory interval. Under these conditions the number of retained qubits required for any attainable fixed positive contrast is $`\log_2 d+O(1)`$.

## A code that can follow any probe preparation

For $`2\leq D\leq d+1`$, let $`r=D-1`$. Take the $`d`$ cyclic blocks of $`r`$ consecutive basis modes in the signal space and write $`P_j`$ for their projectors. The following instrument reserves one level for the reference,

```math
K_j=\frac{|0\rangle\langle0|}{\sqrt d}+\frac{P_j}{\sqrt r}.
```

Each $`K_j`$ has rank $`D`$, and the effects sum to the identity since each signal mode occurs in exactly $`r`$ blocks. Send the normalized branch in $`D`$ coherent levels and its block label classically. The decoder restores the original mode labels. Summation over branches multiplies every reference-to-signal matrix element by $`\sqrt{r/d}`$. It follows that

```math
\gamma_D\ \geq\ \max\left\{\gamma_{\rm C},\sqrt{\frac{D-1}{d}}\,\gamma_{\rm Q}\right\}.
```

For $`n=4`$, $`p=1/16`$, $`d=64`$, the converse gives $`D\geq\lceil0.8^2(64+1/4)-1/4\rceil=41`$. The code with $`D=64`$ has contrast $`\sqrt{63/64}\sqrt{1-(7/8)^8}\gt 0.8`$. These two bounds settle the qubit count. The minimum number of *levels* at this accuracy lies between 41 and 64 inclusive. At general intermediate accuracies and several calibration copies, the exact level-by-level optimum remains open. [Numerical checks](../verification/README.md)
