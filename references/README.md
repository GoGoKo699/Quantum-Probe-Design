# References and attribution

## Educational anchor

John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018). Section 3.1, especially Theorem 3.4, gives the decision meaning of trace distance. Section 3.3.1 covers channel discrimination with a chosen input and auxiliary register. Sections 7.1.1 and 7.2 develop the symmetric subspace and the uniform measures used in the classical benchmark. The bridge works out a three-path experiment using this notation. [Author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) · [Discrimination chapter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Symmetry chapter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) · [Worked bridge](../learning/bridge.md)

## State conversion and estimation

- Maris Ozols, Martin Roetteler and Jérémie Roland, “Quantum rejection sampling” (ITCS 2012). They give a query-complexity characterization for changing the amplitudes of unknown components with a coherent preparation oracle. The independent-copy filter here uses the same amplitude-reweighting principle. The exact coherent discrimination law also uses an operation across the given copies and charges every specimen. [Paper](https://arxiv.org/abs/1103.2774) · [Coherent construction](../science/coherent.md)
- Yuxiang Yang, Giulio Chiribella and Gerardo Adesso, “Certifying quantumness: Benchmarks for the optimal processing of generalized coherent and squeezed states” (2014). Their state-transformation game compares quantum processing with measure-and-prepare strategies and permits verification by an output effect. Their closed-form fidelity benchmarks use special representation properties. Here the known reference and the unknown signal transform differently. The proof resolves the resulting signal-count sectors and optimizes an all-trial decision score. [Paper](https://doi.org/10.1103/PhysRevA.90.042319) · [Classical benchmark](../science/classical.md)
- A. Hayashi, T. Hashimoto and M. Horibe, “Reexamination of optimal quantum state estimation of pure states” (2005). For $`k`$ copies of a uniform pure ray in dimension $`d`$, the optimal mean estimate fidelity is $`(k+1)/(k+d)`$. This ingredient bounds how many calibration examples a classical record requires near unit success. The exact benchmark here also depends on phase relative to a reference and hence on coherence between different values of $`k`$. [Paper](https://doi.org/10.1103/PhysRevA.72.032325) · [Resource laws](../science/controls.md)

## Programmable measurements and learning

- Jaromír Fiurášek, Miloslav Dušek and Radim Filip, “Universal Measurement Apparatus Controlled by Quantum Software” (2002), and Fiurášek and Dušek, “Probabilistic quantum multimeters” (2004). A quantum program selects the measurement applied to a supplied data register. The probabilistic extension studies how often an inconclusive report is needed for a specified error level. In the present experiment the learner controls the detector input, and the unknown detector consumes it. A filter failure still receives an all-trial score. [Universal apparatus](https://doi.org/10.1103/PhysRevLett.89.190401) · [Probabilistic multimeters](https://doi.org/10.1103/PhysRevA.69.032302)
- Alessandro Bisio, Giacomo Mauro D'Ariano, Paolo Perinotti and Michal Sedlák, “Quantum learning algorithms for quantum measurements” (2011). Their learner receives uses of an unknown measuring device during training and later reproduces its measurement. Our detector first becomes accessible at interrogation. Its two candidate signs have identical calibration data. [Paper](https://arxiv.org/abs/1103.0480)
- G. Sentís, J. Calsamiglia, R. Muñoz-Tapia and E. Bagan, “Quantum learning without quantum memory” (2012). For binary classification of a supplied data qubit their collective training measurement and classical memory attain the optimum. This makes the choice of benchmark consequential. A lower bound against tomography alone would leave better classical decision rules open. Our classical optimization ranges over every collective training measurement and all fresh probes. [Paper](https://doi.org/10.1038/srep00708)

## Compression with classical side information

Andreas Bluhm, Lukas Rauber and Michael M. Wolf study quantum compression relative to a set of measurements, allowing unrestricted classical side information. Their task preserves the specified measurement statistics of supplied states. Here the figure of merit is a single discrimination score averaged over detector signs at each unknown direction. The rank-constrained probe channel determines both the exact one-specimen curve and the memory needed to reach the coherent ceiling at finite sample size. [Compression relative to measurements](https://arxiv.org/abs/1708.04898) · [Exact memory results](../science/exact-memory.md)

## Related research projects

| Project | Where the experiment changes |
|---|---|
| [Quantum Learning Batch Threshold](https://github.com/GoGoKo699/Quantum-Learning-Batch-Threshold) | Markers guide a measurement of a payload that has already arrived. Here the calibration changes the physical input to a detector. |
| [Quantum Detector Memory](https://github.com/GoGoKo699/Quantum-Detector-Memory) | One probe works across unknown values of a scalar random-Pauli detector contrast. Here the optimal illumination must follow an unknown mode. |
| [Quantum Reference Identification](https://github.com/GoGoKo699/Quantum-Reference-Identification) | A learner labels a delayed specimen using training copies of reference states. Here the learner prepares the specimen used for interrogation. |
| [Quantum Learning Under Drift](https://github.com/GoGoKo699/Quantum-Learning-Under-Drift) | A memory helps classify a stream of specimens against background as the signal direction refreshes. Here the phase-stable calibration and one paid detector call define a different sample cost. |
| [Collective Quantum Programming](https://github.com/GoGoKo699/Collective-Quantum-Programming) | State copies program a reflection that must work on arbitrary supplied inputs. Here the learner chooses one particular input and earns its score from a classical detector outcome. |

The exact finite-copy optimum here comes from a construction attaining the antipodal trace-distance bound, the adjacent-sector solution for the best classical record, and a control with the direction disclosed after illumination. [Coherent proof](../science/coherent.md) · [Classical proof](../science/classical.md) · [Fixed-illumination control](../science/controls.md)
