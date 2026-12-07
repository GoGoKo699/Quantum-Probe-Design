# Exact memory requirements

A learner may keep an unlimited classical record together with a quantum memory of dimension $`D`$ after calibration. The fresh detector consumes one probe in a space of dimension $`d+1`$. These are distinct resources. The [memory model](memory.md) reduces every permitted protocol, including one that retains an idler at interrogation, to a channel $`\Phi`$ from training to the probe followed by the click decision. The channel admits Kraus operators of rank at most $`D`$. We work on the support of the promised training states and take $`1\le D\le d+1`$.

## Every memory size for one specimen

Let $`\gamma_D`$ denote the optimal worst-direction contrast with one training specimen. The unconstrained contrast is $`\gamma_{\rm Q}=2\sqrt{p(1-p)}`$. The exact fraction retained is

```math
\frac{\gamma_D}{\gamma_{\rm Q}}=
\begin{cases}
1/(2\sqrt d), & D=1,\\[3pt]
\sqrt{(D-1)/d}, & 2\le D\le d+1 .
\end{cases}
```

A classical record alone therefore attains half the contrast of a two-level quantum memory accompanied by classical information, for every $`d\ge1`$.

### Upper bound

Write $`P=I-|0\rangle\langle0|`$ for the signal projector. For one specimen, the part of the training state that changes sign under $`v\mapsto-v`$ is $`\sqrt{p(1-p)}X_v`$, where $`X_v=|0\rangle\langle v|+|v\rangle\langle0|`$. Average the contrast $`\operatorname{Tr}[X_v\Phi(|w_v\rangle\langle w_v|)]`$ over all directions and their relative phases. In the expansion for a Kraus operator $`K`$, the terms with a factor $`e^{2i\theta}`$ or its conjugate disappear. Using $`\mathbb E_v|v\rangle\langle v|=P/d`$ on the remaining terms gives

```math
\frac{\mathbb E_v\gamma(v)}{\gamma_{\rm Q}}
=\frac{1}{d}\operatorname{Re}\sum_K
\langle0|K|0\rangle\,
\overline{\operatorname{Tr}(PKP)} .
```

For each $`K`$, let $`S`$ be its range, $`Q`$ the projector onto $`S`$, $`r=\dim S\le D`$, and $`u=\langle0|Q|0\rangle`$. Cauchy–Schwarz gives

```math
|\langle0|K|0\rangle|\le\sqrt u\,\|K|0\rangle\|,\qquad
|\operatorname{Tr}(PKP)|\le\sqrt{r-u}\,\|KP\|_{\rm HS}.
```

For the second inequality, $`\operatorname{Tr}(PKP)=\langle QP,KP\rangle_{\rm HS}`$ and $`\|QP\|_{\rm HS}^2=r-u`$. Trace preservation gives $`\sum_K\|K|0\rangle\|^2=1`$ and $`\sum_K\|KP\|_{\rm HS}^2=d`$. A second Cauchy–Schwarz inequality, this time on the Kraus sum, shows that

```math
\frac{\mathbb E_v\gamma(v)}{\gamma_{\rm Q}}\le
\sqrt{\frac{1}{d}\max_{0\le u\le1}u(D-u)} .
```

The maximum occurs at $`u=1/2`$ for $`D=1`$ and at $`u=1`$ for every $`D\ge2`$. A worst-direction score is bounded by this average.

### Attainment

For $`D=1`$, the [optimal classical record](classical.md) at one specimen gives $`\gamma_1=\sqrt{p(1-p)/d}`$ at every direction. For $`D\ge2`$, put $`r=D-1`$ and label the signal coordinates cyclically. Let $`P_j`$ project onto the $`r`$ consecutive signal coordinates starting at $`j`$, with $`j=1,\ldots,d`$. The $`d`$ operators

```math
K_j=d^{-1/2}|0\rangle\langle0|+r^{-1/2}P_j
```

form a trace-preserving instrument since every signal coordinate occurs in $`r`$ windows. Each branch has rank $`D`$. Store its index in the classical record and its output in a $`D`$-level quantum system. Decoding the indicated subspace into the detector input multiplies every vacuum-to-signal coherence by $`\sqrt{r/d}`$ after the branches are averaged. This gives the displayed contrast for every direction.

## Minimum memory for the full coherent score at any finite specimen count

For every finite $`n\ge1`$ and $`0\lt p\lt 1`$, attaining $`\gamma_{\rm Q}=\sqrt{1-(1-2p)^{2n}}`$ exactly requires $`d+1`$ coherent memory levels. The learner can attain this dimension by preparing the [optimal probe](coherent.md) during calibration and keeping that probe until the detector becomes available.

To prove necessity, decompose the training vectors into normalized even and odd excitation sectors,

```math
|w_{\pm v}\rangle^{\otimes n}=\sqrt e\,|E_v\rangle\ \pm\sqrt o\,|O_v\rangle,\qquad
|h_{\pm}(v)\rangle=(|E_v\rangle\pm|O_v\rangle)/\sqrt2 .
```

Here $`e,o\gt 0`$ are the total even and odd binomial probabilities. The vectors $`h_\pm(v)`$ have eigenvalues $`\pm 2\sqrt{eo}`$ for the difference of the two pure training density operators. Put $`B_v=\Phi^\dagger(X_v)`$, a Hermitian contraction. Equality in the paired-direction bound requires

```math
\langle h_+(v)|B_v|h_+(v)\rangle=1,\qquad
\langle h_-(v)|B_v|h_-(v)\rangle=-1 .
```

Indeed, the gap from the paired bound is nonnegative at every direction. If its uniform average vanishes, continuity and full support of the direction measure imply that the gap is zero everywhere. Attaining the optimum in the worst direction also forces equality in the uniform average.

The $`+1`$ eigenspace of $`X_v`$ is the line spanned by $`|g_{+,v}\rangle=(|0\rangle+|v\rangle)/\sqrt2`$. Therefore the output of $`\Phi`$ on $`|h_+(v)\rangle`$ is the pure state $`|g_{+,v}\rangle`$. Every Kraus operator consequently obeys

```math
K|h_+(v)\rangle\ \in\ \operatorname{span}\{|0\rangle+|v\rangle\}.
```

Choose a Kraus operator that is nonzero on the promised training support. Such an operator acts nontrivially on at least one $`h_+(v)`$. To see this, each sector $`|v\rangle^{\otimes k}`$ has a nonzero coefficient in $`h_+(v)`$. A phase average of $`h_+(e^{i\theta}v)`$ against $`e^{-ik\theta}`$ extracts that sector. The powers $`|v\rangle^{\otimes k}`$ span the symmetric tensors in degree $`k`$ by polarization. Thus the vectors $`h_+(v)`$ span the whole training support.

Continuity now gives an open patch of directions on which $`K h_+(v)`$ is nonzero. Its range contains $`|0\rangle+|v\rangle`$ for every direction in that patch. These vectors span the entire probe space. In detail, any linear functional annihilating all those vectors vanishes on the reference and the signal directions separately by varying the phase of $`v`$ slightly inside the patch. An open patch of the unit sphere spans the signal space. The rank of $`K`$ is therefore at least $`d+1`$, which forces $`D\ge d+1`$.

These results determine the entire memory curve at one specimen and its upper endpoint at every finite specimen count. The [finite-target bounds](memory.md) address approximate attainment with several specimens. The [independent verifier](../verification/README.md) evaluates the one-specimen constructions and their branch ranks at every memory size for $`d=4`$.
