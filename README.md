# Quantum Probe Design

Two detectors respond to opposite interference patterns. A calibration source supplies weak examples of an unknown mode, and its output is identical whichever detector is installed. Can a learner use those examples to design a single illumination that identifies the detector from a click or silence?

Sending the reference mode alone makes either detector click half the time. Sending the unknown mode alone does the same. An equal superposition with the right relative phase makes one detector always click and the other stay silent. The learner must prepare that interference experiment from physical calibration specimens. Each specimen and the single detector use count.

## Four calibration specimens instead of 1,807

Here the unknown mode lies in a 64-dimensional signal space, and each calibration specimen has probability 1/16 of occupying that space. The detector signs are equally likely. The guarantees hold for every unknown complex mode with its phase fixed relative to the reference.

| Calibration strategy | Specimens needed for 90% success | Detector uses |
| --- | ---: | ---: |
| Optimal coherent preparation of the illumination | **4** | 1 |
| Attenuate the reference until one balanced probe is obtained, counting all failures | **13** | 1 |
| Optimal joint measurement of the entire training set, followed by any classically specified quantum experiment | **1,807** | 1 |

If the illumination and its idler must be fixed before calibration, even revealing the exact mode to the decoder after the detector call gives at most **56.25%** success. The coherent strategy reaches **90.509%** with four specimens. The two results isolate the benefit of using the calibration *before choosing the input*. [Model and theorems](science/README.md) · [Fixed-illumination control](science/controls.md)

## How much of the training has to stay quantum?

The four-specimen strategy needs **six retained qubits** to reach 90% in this example, with unlimited classical records. A seven-qubit register is necessary and sufficient to attain its exact optimum. The memory interval starts after collective calibration processing and ends when the learner may illuminate the detector. A compressible probe prepared early counts toward that memory. [Six-qubit bound and code](science/memory.md) · [Exact memory at the optimum](science/exact-memory.md)

For an arbitrary number of specimens, the coherent optimum depends on the signal weight and specimen count alone. The classical-record optimum also depends on the unknown mode's dimension. A random relative phase between calibration and interrogation reduces both contrasts by a calculable factor. [Coherent construction](science/coherent.md) · [Classical benchmark](science/classical.md) · [Phase reference and specimen costs](science/controls.md)

## Read and reproduce

- [Worked example from Watrous's *The Theory of Quantum Information*](learning/bridge.md) and [thirty learning milestones](learning/milestones.md).
- [Reproduce the threshold counts, detector simulations, and compression checks](verification/README.md). From the repository root, run `python verification/check_interrogation.py` with the listed dependencies.
- [Prior work and attribution](references/README.md) and [question-to-file guide](llms.txt).

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
