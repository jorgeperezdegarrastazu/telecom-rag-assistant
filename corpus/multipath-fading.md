# Multipath Propagation and Fading

## Origin of multipath
In a wireless channel the transmitted signal reaches the receiver through several paths caused by reflection, diffraction and scattering. Each path arrives with its own delay, attenuation and phase, and the received signal is their sum. Constructive and destructive interference between paths produces fast fluctuations of the received power over distances of the order of half a wavelength; this is small-scale fading, as opposed to large-scale effects such as path loss and shadowing.

## Delay spread and coherence bandwidth
The power delay profile describes the received power as a function of excess delay. Its second central moment is the RMS delay spread. The coherence bandwidth is approximately inversely proportional to the delay spread (about 1/(5 times the RMS delay spread) for a correlation of 0.5). If the signal bandwidth is smaller than the coherence bandwidth the channel is flat fading, and all frequencies fade together. If it is larger, the channel is frequency selective and causes inter-symbol interference, which must be handled with equalisers or with OFDM and a cyclic prefix longer than the delay spread.

## Doppler spread and coherence time
Motion of the terminal or of scatterers produces a Doppler shift equal to the speed divided by the wavelength, multiplied by the cosine of the angle of arrival. With scatterers all around the receiver this creates a Doppler spread and the classic Jakes (U-shaped) Doppler spectrum. The coherence time, roughly inversely proportional to the maximum Doppler frequency, indicates how long the channel stays approximately constant. When the symbol period is much shorter than the coherence time the channel is slow fading; otherwise it is fast fading.

## Rayleigh and Rician distributions
When there are many scattered paths and no dominant component, the in-phase and quadrature components of the channel are Gaussian and the envelope follows a Rayleigh distribution, typical of dense urban non-line-of-sight environments. When a strong line-of-sight path exists, the envelope follows a Rician distribution characterised by the K-factor, the ratio between the power of the direct path and the power of the scattered paths. A K-factor of zero (minus infinity in dB) reduces to Rayleigh fading, and a very large K-factor approaches a pure AWGN channel.

## Channel models and simulation
Standard bodies define tapped-delay-line models, such as the 3GPP TDL and CDL models, where each tap has a fixed delay and a fading coefficient. In simulation, multipath is usually reproduced by convolving the signal with a random impulse response whose tap powers follow an exponential power delay profile.
