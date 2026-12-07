# One experiment to identify a detector

A calibration source and an unknown detector share an optical mode. The detector may favor either of two opposite interference patterns. The learner has a single use of the detector. It can use calibration specimens to decide how to illuminate it. The observed outcome is one classical bit.

## What is supplied

Let $`\mathcal H=\mathbb C|0\rangle\oplus V`$, where $`|0\rangle`$ is a known reference mode and $`V=\mathbb C^d`$ is a known signal space with $`d\ge1`$. The unknown unit vector $`v\in V`$ includes its phase relative to the reference. One can encode the reference and signal in distinct paths of a single excitation, so coherence between different total particle numbers is unnecessary.

The calibration source supplies $`n`$ independent copies of a pure state with known signal weight $`0\lt p\lt 1`$,

```math
|w_v\rangle=\sqrt{1-p}\,|0\rangle+\sqrt p\,|v\rangle.
```

Under the equally likely hypotheses $`s=+1,-1`$, the click effect is the rank-one projector onto the corresponding balanced state,

```math
|g_{s,v}\rangle=(|0\rangle+s|v\rangle)/\sqrt2,
\qquad G_s(v)=|g_{s,v}\rangle\langle g_{s,v}|.
```

The other effect is $`I-G_s(v)`$. The detector consumes the probe and returns click or silence. A retained idler is accessible to the learner. The calibration state is identical under the two hypotheses. Illumination in either $`|0\rangle`$ or $`|v\rangle`$ gives a click probability of one half for both signs. With the balanced probe $`|g_{+,v}\rangle`$, a click identifies plus and silence identifies minus with certainty.

Both strategies pay for every calibration specimen and one detector use. They receive no preparation unitary, inverse, additional specimens or classical description of $`v`$. There is no supplied entanglement across a classical handoff. Local quantum ancillas, collective measurements, classical randomness and computation are unrestricted.

| Strategy | Information available when choosing the probe |
|---|---|
| Coherent calibration | Any physical transformation of the joint specimens is allowed. An ancilla can be kept through the detector call and used in decoding. |
| Classical calibration record | The learner can measure all specimens jointly. Only the classical outcome survives to the interrogation stage. It can specify any fresh quantum probe and idler and any decoding rule. |
| Fixed-illumination control | The joint probe and idler are chosen independently of calibration. The decoder receives the exact direction after interrogation. |

## What is optimized

For a fixed direction $`v`$, let $`P(v)`$ be success averaged over the two signs and every internal outcome. The contrast is $`\gamma(v)=2P(v)-1`$. The primary score maximizes the worst-direction success of a single strategy. Uniform measure over unit vectors in $`V`$ is also convenient for the proof. Randomly rotating the signal space, running a strategy in that basis, and undoing the rotation converts its average score into a constant score at every direction. Thus the optimal uniform and worst-direction scores coincide. The known reference is fixed under every rotation.

For $`n\ge1`$ write $`b_k=\binom nk p^k(1-p)^{n-k}`$. The exact optimal contrasts are

```math
\gamma_{\rm Q}=\sqrt{1-(1-2p)^{2n}},
```

```math
\gamma_{\rm C}=
\sum_{k=0}^{n-1}\sqrt{b_k b_{k+1}}\,
\sqrt{\frac{k+1}{d+k}}.
```

With zero specimens both contrasts vanish. A calibrated coherent probe can approach unit contrast with a specimen count independent of the number of signal modes. The classical expression depends explicitly on that dimension. A probe chosen before calibration attains at most $`1/\sqrt d`$ contrast even with exact late knowledge of the mode.

At $`p=1/16`$ and $`d=64`$, the first specimen counts reaching 90% success are 4 for optimal coherent processing, 13 for a single-specimen filter repeated as necessary, and 1,807 for the optimal classical record. The respective successes at those counts are 90.5090%, 91.1880% and 90.0007%. These figures charge the entire specimen budget and one detector query per trial. The advantage concerns calibration copies under the stated handoff and interrogation rules.

## Proofs and checks

| Question | Account |
|---|---|
| Which physical transformation reaches the coherent optimum? | [Coherent probe construction and converse](coherent.md) |
| Why can every classical recipe be reduced to estimating a signed direction? | [Optimal classical benchmark](classical.md) |
| How wide must the quantum memory be in the four-specimen example? | [Six retained qubits with unrestricted classical flags](memory.md) |
| What changes with a fixed input, weak contrast or phase drift? | [Controls, specimen costs and scope](controls.md) |
| How can the finite examples be reproduced? | [Verification](../verification/README.md) |

For the 64-mode example, four specimens reach 90% success with exactly six retained qubits when classical flags and transient computation are unrestricted. For multiple specimens the optimum at intermediate memory dimensions and general accuracy remains open.

The [repository introduction](../README.md) gives the operational example. The [references](../references/README.md) place the results alongside work on state conversion, estimation and quantum learning.

The [exact bounded-memory results](exact-memory.md) give the full curve for one specimen. At any positive finite specimen count, reaching the unrestricted optimum itself requires one coherent level for each of the signal modes and one for the reference.
