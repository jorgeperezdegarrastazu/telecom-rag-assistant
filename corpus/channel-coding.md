# Channel Coding: Block, Cyclic and Modern Codes

## Linear block codes
An (n, k) linear block code maps k information bits to a codeword of n bits, adding n - k redundant bits; the code rate is k/n. Codewords are obtained by multiplying the message by a k x n generator matrix G. A code is systematic when the message bits appear unchanged in the codeword. The parity-check matrix H satisfies c H^T = 0 for every valid codeword c, which gives a simple way to test whether a received word is a codeword.

## Syndrome decoding
When a word r = c + e is received, the syndrome s = r H^T depends only on the error pattern e and not on the transmitted codeword. A zero syndrome means no detectable error. For decoding, each syndrome is associated with the most likely error pattern (its coset leader, usually the lowest-weight pattern), which is then added to r to correct it.

## Minimum distance and error capability
The minimum Hamming distance d_min of a code is the smallest number of positions in which two distinct codewords differ; for linear codes it equals the minimum weight of a non-zero codeword. A code can detect up to d_min - 1 errors and correct up to floor((d_min - 1) / 2) errors. Hamming codes, with n = 2^m - 1 and k = n - m, have d_min = 3, so they correct any single error; the (7,4) Hamming code is the classic example.

## Cyclic codes and CRC
A cyclic code is a linear code in which any cyclic shift of a codeword is also a codeword. Codewords are represented as polynomials and every codeword is a multiple of the generator polynomial g(x), which divides x^n - 1. Encoding and syndrome computation reduce to polynomial division, which is implemented efficiently with linear-feedback shift registers. The Cyclic Redundancy Check (CRC) is a cyclic code used purely for error detection: Ethernet uses CRC-32, and LTE and 5G attach a 24-bit CRC to every transport block.

## Modern codes in mobile networks
Convolutional codes, decoded with the Viterbi algorithm, protected control channels in GSM and LTE. Turbo codes, built from two parallel convolutional encoders and an interleaver with iterative decoding, carried LTE data. 5G NR replaced them with LDPC codes for the data channels, because they decode in parallel at very high throughput, and polar codes for the control channels, which are the first codes proven to achieve capacity on binary-input symmetric channels.
