# Information Theory and Channel Capacity

## Entropy and mutual information
The entropy of a discrete source measures its average information content in bits per symbol: H(X) = - sum p(x) log2 p(x). It is maximal when all symbols are equiprobable, in which case it equals log2 of the alphabet size. Mutual information I(X;Y) = H(X) - H(X|Y) measures how much uncertainty about the input X is removed by observing the output Y of a channel.

## Definition of capacity
The capacity of a channel is the maximum mutual information between input and output over all input distributions. Shannon's noisy-channel coding theorem states that for any rate below capacity there exist codes whose error probability can be made arbitrarily small, while reliable communication at rates above capacity is impossible. Capacity is therefore a hard limit that no modulation or coding scheme can beat.

## Binary symmetric channel
In the binary symmetric channel (BSC) each bit is flipped with crossover probability p. Its capacity is C = 1 - H(p), where H(p) is the binary entropy function. For p = 0 the capacity is 1 bit per channel use, and for p = 0.5 it drops to zero because the output is independent of the input. The binary erasure channel, in which bits are erased with probability e instead of flipped, has capacity 1 - e.

## AWGN channel and the Shannon-Hartley formula
For a band-limited channel with additive white Gaussian noise, the Shannon-Hartley theorem gives C = B log2(1 + S/N) bits per second, where B is the bandwidth in hertz and S/N the linear signal-to-noise ratio. Capacity grows linearly with bandwidth but only logarithmically with SNR, which is why modern systems prefer wider channels and spatial multiplexing over higher transmit power. For example, a 20 MHz channel at 20 dB SNR has a capacity of about 133 Mbit/s.

## Spectral efficiency and the Shannon limit
Dividing capacity by bandwidth gives the maximum spectral efficiency in bit/s/Hz. Expressing the SNR in terms of energy per bit shows that, as the spectral efficiency tends to zero, reliable communication requires Eb/N0 of at least ln 2, that is -1.59 dB. This value is known as the ultimate Shannon limit. Modern codes such as turbo, LDPC and polar codes operate within a fraction of a decibel of the capacity bound.
