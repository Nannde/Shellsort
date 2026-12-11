"""Fresh discovery only: exact-histogram FFT variance of actual integer lifts."""
import numpy as np


def probe(top, t, strata):
    roots = np.arange(top, dtype=np.int64)
    gaps = []
    for s in range(t):
        q = top >> s
        inv = pow(3**s, -1, q)
        gaps.append(q + (inv * (roots % q)) % q)
    gaps = np.array(gaps)
    nfft = 4 * top
    hdiff = np.zeros(nfft)
    for s in range(t):
        for r in range(t):
            hdiff += np.bincount((gaps[s] - gaps[r]) % nfft,
                                minlength=nfft) / top
    second = np.fft.fft(hdiff).real
    mean_square = np.zeros(nfft)
    for residue in range(strata):
        histogram = np.bincount(gaps[:, residue::strata].ravel(),
                                minlength=nfft) / (top // strata)
        mean_square += abs(np.fft.fft(histogram))**2 / strata
    variance = np.maximum(second - mean_square, 0)
    k = int(variance.argmax())
    return {'top': top, 't': t, 'strata': strata,
            'max_conditional_variance_over_t': float(variance[k] / t),
            'frequency_numerator': k, 'frequency_denominator': nfft}


if __name__ == '__main__':
    for t in [2, 4, 6, 8, 10, 12]:
        print(probe(1 << 16, t, 128), flush=True)
