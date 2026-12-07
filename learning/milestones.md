# Thirty milestones in quantum probe design

The first ten targets assemble the experiment from modes, detector outcomes and calibration records. The remaining twenty trace the two optimal strategies, their copy costs and the control experiment that tests why probe preparation matters. Each target names its prerequisites. The worked example uses the same apparatus and notation. [Worked example](bridge.md) · [Scientific overview](../science/README.md)

## Background and preliminaries

### M01. Which part of the mode is known?

Start with a reference path $`|0\rangle`$ and a signal space of dimension $`d`$. A unit vector $`v`$ inside that space specifies both a superposition of signal paths and a phase relative to the reference. Replacing $`v`$ with $`-v`$ leaves its isolated ray unchanged and changes its interference with path zero. [Setup](../science/README.md)

### M02. What does a click mean?

Using M01, construct the normalized templates $`(|0\rangle\pm|v\rangle)/\sqrt2`$. They are orthogonal. Each candidate detector projects onto one template, and its complementary effect represents silence on the same trial. The detector returns a binary classical outcome. [Born probabilities in three paths](bridge.md)

### M03. How does interference identify the sign?

Using M02, compare sending the reference path, the signal path and the balanced plus template. Both basis paths give click probability one half under either detector. The balanced template makes one detector click with certainty and the other stay silent. This calculation identifies what a useful probe must preserve. [Known-mode experiment](../science/README.md)

### M04. What can the training copies reveal?

Using M01–M03, separate the fixed unknown direction from the fair detector sign. The copy state $`\sqrt{1-p}|0\rangle+\sqrt p|v\rangle`$ depends on the direction alone. Any information about the sign must therefore enter through the single detector call, and every calibration specimen has a cost. [Supplied resources](../science/README.md)

### M05. How is a failed attempt scored?

Using M02–M04, average the decision over both signs and all internal outcomes. A fair fallback guess is correct half the time. Translate between success $`P`$, error $`1-P`$ and contrast $`2P-1`$ to compare an occasionally perfect probe with an always available imperfect one. [Single-specimen example](bridge.md)

### M06. What can a retained auxiliary system do?

Using M02 and M05, describe a probe entangled with an idler. A click or silence can leave different conditional states on the idler, available for a further measurement. Trace distance bounds the advantage of that last decision. This is why a simple bound on click probabilities for isolated probes would leave strategies unaccounted for. [Watrous, sections 3.1 and 3.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Classical-record proof](../science/classical.md)

### M07. Where is the classical memory restriction imposed?

Using M04 and M06, put an explicit boundary between calibration and interrogation. A classical-record learner may measure all copies together, then use its recorded outcome to prepare any fresh quantum probe and idler. A coherent learner can transform its calibration into the probe directly. Both have the same number of specimens and detector calls. [Strategy definitions](../science/README.md)

### M08. How can an average bound determine worst-case performance?

Using M01 and M07, rotate only the signal space by a random known unitary. Undo the corresponding change of coordinates for interrogation. Averaging produces the same performance in every direction and preserves the original uniform average. This links uniform-direction calculations to a worst-direction guarantee. [Watrous, section 7.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) · [Score definition](../science/README.md)

### M09. How do many copies organize themselves?

Using M04, expand the tensor power into orthogonal sectors indexed by the number $`k`$ of copies in the signal space. The weight of sector $`k`$ is binomial. Its unknown part behaves as $`|v\rangle^{\otimes k}`$ in the symmetric subspace. Keeping the superposition over $`k`$ leaves phase information accessible. [Watrous, section 7.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) · [Sector representation](../science/coherent.md)

### M10. What makes a comparison of strategies fair?

Combine M03–M09 into one experiment. Fix the weak signal weight, signal dimension and copy count. Prepare the probe under the stated handoff, send it through the detector once, use the returned bit and any permitted idler, and score the sign over every trial. This protocol also specifies how to compare finite examples with asymptotic copy laws. [Complete model](../science/README.md)

## Narrative and innovation

### M11. How far can one unprocessed specimen go?

Using M03–M05, send the weak calibration state directly. Its two possible click probabilities are $`1/2\pm\sqrt{p(1-p)}`$. A click-to-plus rule achieves contrast $`2\sqrt{p(1-p)}`$ without estimating the direction. This supplies an exact one-copy benchmark for the collective construction. [Worked probabilities](bridge.md) · [Coherent optimum](../science/coherent.md)

### M12. How can a filter prepare the ideal input?

Using M03 and M11 for $`p\le1/2`$, attenuate only the reference amplitude by $`\sqrt{p/(1-p)}`$. The success result produces a balanced probe with probability $`2p`$. Repeating on independent specimens up to the fixed budget and guessing fairly on complete failure gives unconditional error $`(1-2p)^n/2`$. [Physical strategy](../science/coherent.md)

### M13. Which two directions limit any coherent strategy?

Using M05, M06 and M08, pair $`v`$ with $`-v`$. The two detectors exchange places under this change. The training inputs have single-copy overlap $`1-2p`$. The Holevo–Helstrom bound on their tensor powers limits the contrast of every allowed strategy, including those with an idler. [Watrous, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Antipodal converse](../science/coherent.md)

### M14. Where is this distinguishing information stored?

Using M09 and M13, observe that the change $`v\mapsto -v`$ multiplies sector $`k`$ by $`(-1)^k`$. Let $`e,o`$ be the even and odd sector weights. Their difference is $`(1-2p)^n`$. The trace-distance ceiling becomes $`2\sqrt{eo}`$, linking the upper bound to two quantities the circuit designer knows. [Parity decomposition](../science/coherent.md)

### M15. Why pair neighboring signal counts?

Using M09 and M14, consider two ways to leave $`k`$ signals in the discarded registers. A sector with $`k`$ signals can emit the reference path, and a sector with $`k+1`$ can emit one signal in state $`v`$. The two branches leave identical residual states and can therefore interfere in the outgoing probe. [Neighboring-sector construction](../science/coherent.md)

### M16. Can adjacent pairs use all the parity weight?

Using M14 and M15, form the two binomial count distributions conditioned on even and odd parity. Their consecutive probability ratios give an interlacing of cumulative probabilities. A common uniform quantile then pairs even and odd counts that differ by one. Each conditionally normalized distribution retains its full mass. [Coupling proof](../science/coherent.md)

### M17. Why is the coherent preparation a physical operation?

Using M15 and M16, split each sector with coefficients whose squared magnitudes sum to one. The signal branch uses the inclusion of a symmetric tensor into one signal register and its remaining registers. Branches from distinct input sectors have distinct total signal counts, so the map preserves inner products and works for every unknown $`v`$. [Isometry and normalization](../science/coherent.md)

### M18. When does the coherent upper bound become an equality?

Using M13–M17, sum the interference terms carried by the matched pairs. The edge masses sum to one, giving contrast $`2\sqrt{eo}=\sqrt{1-(1-2p)^{2n}}`$. The resulting score is independent of $`d`$. At $`p=1/2`$ the first specimen is already a perfect probe. [Proof of optimality](../science/coherent.md)

### M19. What information in a classical outcome matters?

Using M02, M07 and M08, condition on a training outcome $`x`$ and form the posterior mean vector $`m_x=\mathbb E[v\mid x]`$. Averaging the two click effects and taking their difference cancels the diagonal parts and leaves $`|0\rangle\langle m_x|+|m_x\rangle\langle0|`$. This identifies the direction that the recorded information makes available. [Posterior reduction](../science/classical.md)

### M20. Can a fresh entangled probe improve on that direction?

Using M06 and M19, apply trace-norm duality to the two possible idler output differences for a fixed record. The best conditional contrast is $`\|m_x\|`$. Sending a balanced probe along the normalized posterior mean attains it. When the mean vanishes the best possible conditional success is one half. [Optimal conditional probe](../science/classical.md)

### M21. Why must the estimator recover a phase?

Using M01, M19 and M20, express the score of an estimated unit vector $`u`$ as $`\operatorname{Re}\langle u|v\rangle`$. An estimate of the correct ray with phase error $`\pi`$ reverses the detector assignment. The usual squared fidelity of rays is therefore useful for a bound and insufficient to characterize the exact score. [Directional score](../science/classical.md) · [Ray-estimation comparison](../references/README.md)

### M22. What does covariance buy the optimal classical measurement?

Using M08, M09 and M21, describe a uniform-direction measurement by rotating a positive seed. The trace of each diagonal block of its seed equals $`D_k=\binom{d+k-1}{k}`$, the dimension of the corresponding symmetric space. This condition enforces measurement normalization while permitting off-diagonal blocks. [Covariant optimization](../science/classical.md)

### M23. Which classical score terms survive averaging?

Using M21 and M22, rotate every signal by a common phase. Sector $`k`$ acquires phase $`e^{ik\phi}`$, while the linear score contains a single phase factor. Integration over $`\phi`$ leaves adjacent sectors only. The Haar moment on the higher symmetric sector then determines the weight of each surviving term. [Adjacent-sector integral](../science/classical.md)

### M24. Can one measurement attain all the adjacent bounds?

Using M22 and M23, bound each off-diagonal seed block by positivity and its two diagonal traces. Then use a rank-one seed whose component at count $`k`$ is $`\sqrt{D_k}|u\rangle^{\otimes k}`$. Its rotation defines a normalized measurement and saturates the bounds for all neighboring sectors simultaneously. [Optimal seed](../science/classical.md)

### M25. Where does the penalty for many signal modes enter?

Using M09 and M22–M24, read each term of the exact classical contrast as $`\sqrt{b_k b_{k+1}}`$ multiplied by $`\sqrt{(k+1)/(d+k)}`$, with $`b_k`$ the binomial probability. The first factor rewards coherent weight in neighboring sectors; the second is the price of converting that evidence into a classical directional estimate. [Exact classical theorem](../science/classical.md)

### M26. How many copies are needed at high confidence?

Using M12, M18, M21 and M25, follow the two independent bounds on classical cost. Phase-insensitive ray estimation bounds the achieved contrast from above. Filtering copies and estimating the successful balanced states supplies an attainable accuracy. For $`d\ge2`$, $`0\lt p\le1/4`$ and error $`0\lt \epsilon\le1/8`$, these give classical cost $`\Theta(d/(p\epsilon))`$, while the exact coherent score gives $`\Theta(\log(1/\epsilon)/p)`$. [Specimen bounds](../science/controls.md)

### M27. Does perfect knowledge after the detector fires suffice?

Using M06 and M10, prepare the full probe-idler state independently of calibration and reveal the true direction at decoding. Its mean overlap with the selected signal component is bounded by the probe's signal weight divided by $`d`$. An idler with orthogonal path labels attains the resulting optimal contrast $`1/\sqrt d`$. Timing alone can constrain this control even with exact late information. [Fixed-illumination theorem](../science/controls.md)

### M28. What survives detector imbalance or phase drift?

Using M02, M21 and M25, replace the balanced template by one with known signal weight $`r`$. The interference term and both optimal contrasts scale by $`2\sqrt{r(1-r)}`$. An independent calibration-to-query phase drift scales contrast by the magnitude of its first circular moment. Uniform drift makes the two signs indistinguishable. [Extensions](../science/controls.md)

### M29. How does a finite experiment reveal the three costs?

Using M05, M12, M18 and M25, set $`d=64`$ and $`p=1/16`$. Evaluate success at the first crossing and its preceding integer for each strategy. A 90% target takes 4 specimens for the coherent optimum, 13 for the simple filter, and 1,807 for the classical-record optimum. The fixed-illumination control from M27 tops out at 56.25% even with exact late knowledge. [Verification commands](../verification/README.md) · [Model and values](../science/README.md)

### M30. Which advantage does this experiment establish?

Combine M10, M18, M25–M29 to account for the identical calibration source, the shared reference, the information that crosses the handoff and the one detector call. The coherent strategy carries directional information into the probe. Its competitor can perform any collective training measurement and any quantum experiment selected by its classical result. Their copy costs quantify the value of retaining that coherence for this one experimental decision. With four specimens in the 64-mode example, derive why 41–64 levels imply precisely six qubits for 90%, and why achieving the exact unrestricted score takes seven. [Memory construction and converse](../science/memory.md) · [Ceiling theorem](../science/exact-memory.md) [Scientific synthesis](../science/README.md) · [Attribution and neighboring models](../references/README.md)
