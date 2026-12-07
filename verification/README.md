# Reproduce the interrogation scores

Run the verifier from the repository root with Python 3.9 or newer and NumPy.

```sh
python -m pip install numpy
python verification/check_interrogation.py
```

The example uses a 64-dimensional hidden direction, training signal weight 1/16, and a balanced test detector. The entries give success probabilities over all trials. The last two columns straddle the target of 90%. Since each learner can discard an extra specimen, they determine the minimum count for each displayed strategy or optimum.

| Method | Specimens needed | Success with one fewer | Success at the count |
| --- | ---: | ---: | ---: |
| Optimal coherent training | 4 | 0.871215800242 | 0.905089830838 |
| Filter each specimen and use the first success | 13 | 0.899291381000 | 0.911879958375 |
| Optimal collective measurement of training followed by a classical record | 1,807 | 0.899967223344 | 0.900007185412 |

The filter row refers to the stated protocol, including random guessing when every filter fails. With four specimens, the bounded-memory converse requires at least 41 coherent levels for 90% success. A code with 64 levels attains the target, so six stored qubits are necessary and sufficient. The fixed-query calculation gives 0.5625 even when a genie reveals the direction after the probe enters the detector.

## Independent finite checks

- The coherent check builds an isometry explicitly in the occupation basis, checks its orthonormal columns, then applies it to the encoded training amplitudes for five seeded complex directions per case. It traces out the residual systems and evaluates the click probabilities of both physical detectors.
- The classical check integrates the output density of the proposed covariant measurement over a complex unit sphere. It verifies that this density integrates to one and computes its directional score from radial and angular quadrature.
- The fixed-query check contracts the two detector effects against a fixed entangled probe and diagonalizes the resulting difference on the idler. The trace norm gives the score for the optimal final measurement when the direction is revealed.
- The one-specimen check tests every memory size from one through five levels at hidden dimension four. It builds a finite rank-one measurement-and-preparation channel or a finite subspace code, then directly averages the detector contrast over coordinate directions and four relative phases. These directions reproduce the moments entering the [one-specimen memory law](../science/exact-memory.md).
- The hybrid-memory check builds a discrete instrument from cyclic coordinate subsets. It verifies the rank of every branch, the trace-preserving sum, and the predicted attenuation of every vacuum-to-signal matrix element.
- The threshold check sums normalized binomial weights outwards from their mode. This keeps the computation stable for 1,807 specimens. The implementation uses a neighboring-sector sum for the classical result.

| Hidden dimension | Specimens | Training signal weight | Coherent success | Classical-record success |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 2 | 1/4 | 0.984122918276 | 0.724879763210 |
| 3 | 3 | 1/16 | 0.871215800242 | 0.622052609956 |
| 3 | 2 | 1/4 | 0.984122918276 | 0.686709109209 |
| 2 | 2 | 3/4 | 0.984122918276 | 0.741626587737 |

The script checks finite implementations and numerical values. The optimality and dimension bounds follow from the [scientific account](../science/README.md).
