# Choosing what to send into a detector

An interferometer accepts a single excitation in any of three paths. Path zero serves as a known reference. Two other paths carry an unknown signal mode, which may itself be a superposition. A calibration source and the interferometer agree on this mode and its phase. The detector flashes for one interference pattern and stays dark for the orthogonal pattern. A technician may send one probe to find out which pattern produces the flash.

## Start from a measurement effect

John Watrous's *The Theory of Quantum Information* (Cambridge University Press, 2018) gives the tools for following this experiment. Section 3.1, especially Theorem 3.4, turns a difference between two candidate states into the largest possible binary decision advantage. Section 3.3.1 applies the same question to an unknown channel that accepts an input chosen by the experimenter. Sections 7.1.1 and 7.2 explain the symmetric spaces and uniform measures that arise when several identical calibration states share an unknown direction. The author makes the chapters available individually. [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) · [Book and errata](https://cs.uwaterloo.ca/~watrous/TQI/)

Call the signal direction $`|v\rangle`$. The two candidate click effects are the projectors onto $`(|0\rangle+|v\rangle)/\sqrt2`$ and $`(|0\rangle-|v\rangle)/\sqrt2`$. Watrous writes a measurement as a collection of positive operators summing to the identity. Here the operators are the click effect $`G_s(v)`$ and the silence effect $`I-G_s(v)`$, where $`s`$ is the unknown sign. For an input state $`\rho`$, the probability of a click is $`\operatorname{Tr}[\rho G_s(v)]`$.

## One calibration specimen, one detector call

Take the actual signal to be $`|v\rangle=(|1\rangle+i|2\rangle)/\sqrt2`$. This choice lets us calculate what happens. The technician receives only the specimen. Set the signal weight to $`p=1/4`$. The source then supplies

```math
|w_v\rangle=\tfrac{\sqrt3}{2}|0\rangle+\tfrac12|v\rangle .
```

Sending the reference path alone gives a click with probability one half under either sign. Sending the calibration specimen directly gives

```math
\Pr(\mathrm{click}\mid +)=\frac{2+\sqrt3}{4},
\qquad
\Pr(\mathrm{click}\mid -)=\frac{2-\sqrt3}{4}.
```

The technician guesses plus on a click and minus on silence. With equal priors the success is $`(2+\sqrt3)/4`$, about 93.3%. The two amplitudes interfere in the detector. The decision uses the sign of their interference even though the technician never learns which two paths make up $`v`$.

What could a classical calibration record do in the same three-path apparatus? With a single specimen, the optimal contrast is $`\sqrt{p(1-p)/d}`$, where $`d=2`$ counts the signal paths. This gives success $`(1+\sqrt{3/32})/2`$, about 65.3%. This value already optimizes over every measurement of the specimen, every classical outcome and every fresh probe selected using that outcome. [One-copy specialization of the classical optimum](../science/classical.md)

## Why several specimens help

Forwarding one specimen leaves the reference and signal unbalanced. With $`p=1/4`$, an attenuator can transmit the reference amplitude with factor $`1/\sqrt3`$ and leave the signal amplitude intact. Its success flag occurs with probability one half. On success the outgoing probe is balanced, so it reads the detector sign perfectly. If every attempt in a budget of $`n`$ specimens fails, the technician still uses the detector and guesses fairly. The overall success of this procedure is $`1-2^{-n-1}`$. One attempt gives 75%, below the 93.3% obtained by sending a single specimen directly. A perfect conditional probe and a strong all-trial decision score answer different experimental questions. [Filtering and optimal coherent preparation](../science/coherent.md)

The optimal joint operation can do better. Two copies have components containing zero, one or two signal excitations. More precisely, the count refers to the number of registers in the signal subspace. For $`p=1/4`$ their probabilities are $`9/16,6/16,1/16`$. Changing $`v`$ to $`-v`$ reverses only the middle amplitude. Thus the even and odd parts have weights $`10/16`$ and $`6/16`$. A fixed transformation can convert their coherence into interference at the detector, giving contrast $`2\sqrt{(10/16)(6/16)}=\sqrt{15}/4`$, or about 98.4% success. The construction pairs neighboring signal counts so that, after producing the reference or signal part of the probe, the remaining registers agree and the amplitudes can interfere. [Neighboring-sector construction](../science/coherent.md)

## From the example to the theorem

Three steps connect the textbook to the copy bounds.

1. Pair $`v`$ with $`-v`$. These directions exchange the two detectors. The optimal decision for any probe and retained auxiliary system is bounded by the trace distance between their two training states. Their single-copy overlap is $`1-2p`$. The neighboring-sector operation reaches the resulting bound for every direction. [Coherent optimum](../science/coherent.md)
2. Condition on a classical training outcome. The difference between the two expected click effects depends only on the posterior mean vector $`\mathbb E[v\mid x]`$. A fresh probe aligned with that vector saturates the conditional bound. Computing the optimal measurement on training data requires the symmetric-space moments of the uniform prior and the coherence between adjacent signal counts. [Classical optimum](../science/classical.md)
3. Change when the direction is supplied. Preparing the probe independently of calibration and learning $`v`$ exactly after the detector fires gives optimal contrast $`1/\sqrt d`$, even with a retained auxiliary system. This control isolates the gain from **choosing the illumination**. [Control experiment and scope](../science/controls.md)

At $`d=64`$ and $`p=1/16`$, 90% correct sign decisions require four specimens with the optimal coherent operation and 1,807 with the best classical record. Both use the detector once. The explicit filter first exceeds 90% at 13 specimens. [Scientific account](../science/README.md) · [Finite verification](../verification/README.md) · [Thirty milestones](milestones.md)
