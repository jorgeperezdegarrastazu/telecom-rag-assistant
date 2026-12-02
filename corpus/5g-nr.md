# 5G New Radio (NR)

## Usage scenarios
The ITU IMT-2020 framework defines three families of services that 5G must support. Enhanced Mobile Broadband (eMBB) targets peak data rates of up to 20 Gbit/s in the downlink and a much higher user-experienced throughput than 4G. Ultra-Reliable Low-Latency Communications (URLLC) targets a user-plane latency of about 1 ms with a reliability of 99.999 %, which enables industrial automation, remote surgery or vehicle-to-everything services. Massive Machine-Type Communications (mMTC) targets a connection density of one million devices per square kilometre with low cost and long battery life.

## Frequency ranges
NR operates in two frequency ranges. FR1 covers the sub-6 GHz bands (410 MHz to 7.125 GHz) and offers good coverage and building penetration; the 3.5 GHz band (n78) is the main 5G band in Europe. FR2 covers millimetre-wave bands (24.25 GHz to 71 GHz) with very wide channels of up to 400 MHz but a short range, so it relies heavily on beamforming with large antenna arrays.

## Flexible numerology
Unlike LTE, which uses a fixed 15 kHz subcarrier spacing, NR uses a scalable numerology: the subcarrier spacing is 15 kHz multiplied by 2 to the power mu, giving 15, 30, 60, 120 or 240 kHz. A wider spacing shortens the OFDM symbol and the slot, which reduces latency and makes the waveform more robust against phase noise and Doppler at high carrier frequencies. A slot always contains 14 OFDM symbols, so with 30 kHz spacing a slot lasts 0.5 ms. Mini-slots of 2, 4 or 7 symbols allow transmissions to start without waiting for a slot boundary, which is key for URLLC.

## Deployment options and core network
In the Non-Standalone (NSA) option, the 5G radio (gNB) is anchored to an LTE eNB and the 4G Evolved Packet Core, an approach known as EN-DC dual connectivity. It allowed operators to launch 5G quickly. In the Standalone (SA) option the gNB connects to the 5G Core (5GC), a service-based architecture in which network functions such as the AMF (access and mobility), SMF (session management) and UPF (user plane) expose HTTP-based interfaces to each other.

## Network slicing
Network slicing lets an operator run several logical end-to-end networks on the same physical infrastructure. Each slice is identified by an S-NSSAI and can be tuned for a service type, for example a low-latency slice for factory robots and a high-capacity slice for video. Slicing depends on the virtualised, cloud-native design of the 5G Core and on SDN in the transport network.
