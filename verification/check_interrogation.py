#!/usr/bin/env python3
"""Reproduce balanced-detector scores and independently test finite cases."""
from itertools import product
from math import comb, expm1, factorial, fsum, log, log1p, prod, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss


def binomial_weights(n, p):
    """Start at a mode and normalize relative masses to avoid underflow there."""
    if not n >= 0 or not 0 < p < 1:
        raise ValueError("Expected n >= 0 and 0 < p < 1.")
    mode = min(n, int((n + 1) * p))
    mass = np.zeros(n + 1)
    mass[mode] = 1.0
    for k in range(mode, 0, -1):
        mass[k - 1] = mass[k] * k / (n - k + 1) * ((1 - p) / p)
    for k in range(mode, n):
        mass[k + 1] = mass[k] * (n - k) / (k + 1) * (p / (1 - p))
    return mass / fsum(mass)


def balanced_scores(d, n, p):
    if d < 1:
        raise ValueError("Expected a positive hidden-direction dimension.")
    weights = binomial_weights(n, p)
    k = np.arange(n, dtype=float)
    classical_bias = fsum(np.sqrt(weights[:-1] * weights[1:] * ((k + 1) / (d + k))))
    if n == 0:
        coherent_bias = 0.0
    elif p == 0.5:
        coherent_bias = 1.0
    else:
        coherent_bias = sqrt(-expm1(2 * n * log(abs(1 - 2 * p))))
    filter_probability = 2 * min(p, 1 - p)
    if n == 0:
        filter_bias = 0.0
    elif filter_probability == 1:
        filter_bias = 1.0
    else:
        filter_bias = -expm1(n * log1p(-filter_probability))
    return tuple((1 + x) / 2 for x in (coherent_bias, filter_bias, classical_bias))


def classical_covariant_quadrature(d, n, p):
    """Integrate the physical POVM outcome density at one chosen true v."""
    if d < 2:
        raise ValueError("The quadrature below uses the sphere law for d >= 2.")
    weights = binomial_weights(n, p)
    multiplicities = np.array([comb(d + k - 1, k) for k in range(n + 1)])
    amplitudes = np.sqrt(weights * multiplicities)
    # The squared modulus relative to the guessed unit vector has Beta(1,d-1) law.
    order = max(32, n + d + 3)
    roots, weights_gl = leggauss(order)
    u = (roots + 1) / 2
    radial_weights = weights_gl / 2 * (d - 1) * (1 - u) ** (d - 2)
    phases = np.exp(2j * np.pi * np.arange(2 * order) / (2 * order))
    overlap = np.sqrt(u[:, None]) * phases[None, :]
    likelihood = np.abs(np.polynomial.polynomial.polyval(overlap, amplitudes)) ** 2
    np.testing.assert_allclose(radial_weights @ likelihood.mean(axis=1), 1, atol=5e-13)
    score = radial_weights @ (overlap.real * likelihood).mean(axis=1)
    return (1 + score) / 2


def coupled_isometry(d, n, p):
    """Construct a sparse-in-principle physical isometry for small exact sectors."""
    counts = [x for x in product(range(n + 1), repeat=d) if sum(x) <= n]
    loc = {x: j for j, x in enumerate(counts)}
    weights = binomial_weights(n, p)
    parities = [fsum(weights[::2]), fsum(weights[1::2])]
    normalized = [w / parities[k % 2] for k, w in enumerate(weights)]
    # edges[k+1] matches sectors k and k+1; imaginary endpoint edges are zero.
    edges = np.zeros(n + 2)
    for k in range(n):
        edges[k + 1] = normalized[k] - edges[k]
    if min(edges) < -1e-13:
        raise AssertionError("A coupling edge has negative probability.")
    edges = np.maximum(edges, 0)
    np.testing.assert_allclose(edges[:-1] + edges[1:], normalized, atol=2e-13)
    dim = len(counts)
    mapping = np.zeros((d + 1, dim, dim))
    for j, x in enumerate(counts):
        k = sum(x)
        mapping[0, j, j] = sqrt(edges[k + 1] / normalized[k])
        for i, occupation in enumerate(x):
            if occupation:
                residual = list(x)
                residual[i] -= 1
                mapping[i + 1, loc[tuple(residual)], j] = sqrt(
                    edges[k] / normalized[k] * occupation / k
                )
    flat = mapping.reshape((d + 1) * dim, dim)
    np.testing.assert_allclose(flat.T @ flat, np.eye(dim), rtol=0, atol=1e-11)
    return counts, weights, flat


def coherent_direct_trials(d, n, p, rng):
    counts, weights, mapping = coupled_isometry(d, n, p)
    answer = []
    for _ in range(5):
        v = rng.normal(size=d) + 1j * rng.normal(size=d)
        v /= np.linalg.norm(v)
        amplitudes = []
        for x in counts:
            k = sum(x)
            multinomial = factorial(k) // prod(factorial(xi) for xi in x)
            amplitudes.append(sqrt(weights[k] * multinomial) * prod(v**x))
        output = (mapping @ amplitudes).reshape(d + 1, len(counts))
        probe = output @ output.conj().T
        positive = np.r_[1, v] / sqrt(2)
        negative = np.r_[1, -v] / sqrt(2)
        plus_click = np.vdot(positive, probe @ positive).real
        minus_click = np.vdot(negative, probe @ negative).real
        answer.append((1 + plus_click - minus_click) / 2)
    return np.array(answer)


def fixed_probe_genie(d, rng):
    """Return balanced success using a fixed entangled probe and late knowledge of v."""
    v = rng.normal(size=d) + 1j * rng.normal(size=d)
    v /= np.linalg.norm(v)
    positive = np.r_[1, v] / sqrt(2)
    negative = np.r_[1, -v] / sqrt(2)
    contrast = np.outer(positive, positive.conj()) - np.outer(negative, negative.conj())
    # Schmidt amplitudes of the probe; indices label query and idler respectively.
    schmidt = np.r_[1 / sqrt(2), np.full(d, 1 / sqrt(2 * d))]
    idler_contrast = schmidt[:, None] * contrast.T * schmidt[None, :]
    return (1 + fsum(np.abs(np.linalg.eigvalsh(idler_contrast)))) / 2


def block_memory_check(d, memory_dimension, rng):
    """Compress a general query through a classical index and a bounded Hilbert space."""
    r = memory_dimension - 1
    signal = np.arange(r)
    sample = rng.normal(size=(d + 1, d + 1)) + 1j * rng.normal(size=(d + 1, d + 1))
    probe = sample @ sample.conj().T
    probe /= np.trace(probe)
    coded = np.zeros_like(probe)
    trace_test = np.zeros_like(probe)
    for start in range(d):
        # Every signal coordinate occurs in exactly r cyclically shifted subspaces.
        tag = np.zeros(d + 1)
        tag[0] = 1 / sqrt(d)
        tag[1 + (start + signal) % d] = 1 / sqrt(r)
        branch = np.diag(tag)
        assert np.linalg.matrix_rank(branch) == memory_dimension
        coded += branch @ probe @ branch
        trace_test += branch @ branch
    np.testing.assert_allclose(trace_test, np.eye(d + 1), atol=1e-13)
    np.testing.assert_allclose(coded[0, 1:], sqrt(r / d) * probe[0, 1:], atol=1e-13)
    for _ in range(4):
        v = rng.normal(size=d) + 1j * rng.normal(size=d)
        v /= np.linalg.norm(v)
        detector = np.zeros_like(probe)
        detector[1:, 0] = v
        detector[0, 1:] = v.conj()
        expected = sqrt(r / d) * np.trace(detector @ probe)
        np.testing.assert_allclose(np.trace(detector @ coded), expected, atol=1e-13)


def one_specimen_memory_curve(d, p):
    # Four phases per direction reproduce the moments needed for this score.
    directions = [phase * e for e in np.eye(d) for phase in (1, -1, 1j, -1j)]
    for memory in range(1, d + 2):
        if memory == 1:
            kraus = []
            for e in directions:
                readout = np.r_[1, sqrt(d) * e] / sqrt(len(directions))
                proposal = np.r_[1, e] / sqrt(2)
                kraus.append(np.outer(proposal, readout.conj()))
        else:
            kraus = []
            for j in range(d):
                tag = np.zeros(d + 1)
                tag[0] = 1 / sqrt(d)
                tag[1 + (j + np.arange(memory - 1)) % d] = 1 / sqrt(memory - 1)
                kraus.append(np.diag(tag))
        completeness = sum(operator.conj().T @ operator for operator in kraus)
        np.testing.assert_allclose(completeness, np.eye(d + 1), atol=1e-13)
        assert max(np.linalg.matrix_rank(operator) for operator in kraus) == memory
        biases = []
        for v in directions:
            training = np.r_[sqrt(1 - p), sqrt(p) * v]
            state = np.outer(training, training.conj())
            output = sum(operator @ state @ operator.conj().T for operator in kraus)
            biases.append(2 * (output[0, 1:] @ v).real)
        attenuation = 1 / (2 * sqrt(d)) if memory == 1 else sqrt((memory - 1) / d)
        expected = 2 * sqrt(p * (1 - p)) * attenuation
        np.testing.assert_allclose(np.mean(biases), expected, atol=1e-13)


def main():
    rng = np.random.default_rng(7919)
    for d, n, p in ((2, 2, 1 / 4), (3, 3, 1 / 16), (3, 2, 1 / 4), (2, 2, 3 / 4)):
        coherent, _, classical = balanced_scores(d, n, p)
        np.testing.assert_allclose(coherent_direct_trials(d, n, p, rng), coherent, atol=2e-12)
        np.testing.assert_allclose(classical_covariant_quadrature(d, n, p), classical, atol=2e-12)
        print(f"d={d}, n={n}, p={p:g}: coherent {coherent:.12f}, classical {classical:.12f}")

    d, p, target = 64, 1 / 16, 0.9
    for column, name, count in ((0, "coherent", 4), (1, "filter", 13), (2, "classical", 1807)):
        before = balanced_scores(d, count - 1, p)[column]
        at_count = balanced_scores(d, count, p)[column]
        assert before < target <= at_count
        print(f"{name}: n={count - 1} gives {before:.12f}; n={count} gives {at_count:.12f}")

    one_specimen_memory_curve(4, p)
    print("one-specimen curve: all memory dimensions 1 through 5 checked at d=4")
    for memory_d in (2, 3, 5):
        block_memory_check(4, memory_d, rng)
    target_bias = 2 * target - 1
    n = 4
    coherent_bias = 2 * balanced_scores(d, n, p)[0] - 1
    smallest_allowed = min(D for D in range(1, d + 2) if (n*p + D)/(n*p + d) >= target_bias**2)
    smallest_constructed = min(
        D for D in range(2, d + 2) if coherent_bias * sqrt((D - 1) / d) >= target_bias
    )
    assert (smallest_allowed, smallest_constructed) == (41, 64)
    print(f"hybrid memory at n=4: at least {smallest_allowed} levels, "
          f"{smallest_constructed} suffice (six qubits)")

    fixed = fixed_probe_genie(d, rng)
    np.testing.assert_allclose(fixed, (1 + 1 / sqrt(d)) / 2, atol=1e-13)
    print(f"fixed query with direction revealed after it enters the detector: {fixed:.12f}")


if __name__ == "__main__":
    main()
