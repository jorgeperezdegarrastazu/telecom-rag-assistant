# Wi-Fi (IEEE 802.11) Wireless LANs

## Medium access with CSMA/CA
Wi-Fi stations share the channel using Carrier Sense Multiple Access with Collision Avoidance (CSMA/CA). Before transmitting, a station senses the medium; if it has been idle for a DIFS interval it starts a random backoff counter drawn from the contention window and transmits when the counter reaches zero. Unicast frames are acknowledged after a short SIFS interval, and a missing ACK doubles the contention window (binary exponential backoff). Collisions cannot be detected while transmitting on a radio, which is why Wi-Fi avoids them instead of detecting them as classic Ethernet did.

## Hidden node problem
Two stations that both hear the access point but not each other can transmit at the same time and collide at the AP. This is the hidden node problem. The optional RTS/CTS handshake mitigates it: the sender transmits a short Request To Send, the AP answers with a Clear To Send that every station in range hears, and the other stations set their Network Allocation Vector (NAV) and stay silent for the announced duration.

## Generations of the standard
802.11b (Wi-Fi 1) used DSSS in 2.4 GHz at up to 11 Mbit/s. 802.11a and 802.11g introduced OFDM at up to 54 Mbit/s. 802.11n (Wi-Fi 4) added MIMO and 40 MHz channels. 802.11ac (Wi-Fi 5) works only in 5 GHz with up to 160 MHz channels, 256QAM and downlink multi-user MIMO. 802.11ax (Wi-Fi 6/6E) brings OFDMA, 1024QAM, uplink MU-MIMO, Target Wake Time for battery saving, and in 6E the 6 GHz band. 802.11be (Wi-Fi 7) adds 320 MHz channels, 4096QAM and Multi-Link Operation.

## OFDMA in Wi-Fi 6
Before Wi-Fi 6, a single station occupied the whole channel for each transmission, which was inefficient for many small packets. With OFDMA the access point splits the channel into Resource Units (RUs) of 26 to 996 tones and serves several stations in the same transmission, which reduces latency and overhead in dense scenarios such as stadiums or offices.

## Frequency bands and channel planning
In 2.4 GHz only three non-overlapping 20 MHz channels exist in Europe (1, 6 and 11 in a typical plan), so co-channel interference is common. The 5 GHz band offers many more channels, but some require Dynamic Frequency Selection (DFS) to avoid radar. The 6 GHz band, opened for Wi-Fi 6E, provides a wide clean spectrum with no legacy devices.
