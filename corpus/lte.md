# LTE (4G) Radio Access and Core

## Multiple access
LTE uses OFDMA in the downlink, dividing the bandwidth into orthogonal subcarriers spaced 15 kHz apart so that users can be scheduled on different parts of the spectrum. In the uplink it uses SC-FDMA (DFT-spread OFDM), which has a lower peak-to-average power ratio (PAPR) than plain OFDMA and therefore lets the handset power amplifier work more efficiently and save battery.

## Resource grid
The smallest unit that the scheduler allocates is the Physical Resource Block (PRB): 12 subcarriers (180 kHz) during one 0.5 ms slot. Two slots form a 1 ms subframe, also called the Transmission Time Interval (TTI), and ten subframes form a 10 ms radio frame. A 20 MHz carrier contains 100 PRBs. One subcarrier during one OFDM symbol is called a resource element. A cyclic prefix is added to every OFDM symbol to absorb the delay spread of the channel and avoid inter-symbol interference.

## Evolved Packet Core
The LTE base station is the eNodeB, which connects to the Evolved Packet Core (EPC). The MME handles signalling, authentication and mobility; the Serving Gateway (S-GW) anchors the user plane during handovers between eNodeBs; the PDN Gateway (P-GW) connects the user to external IP networks and allocates its IP address; the HSS stores subscriber profiles. eNodeBs are interconnected through the X2 interface and reach the core through S1.

## Signal quality measurements
The handset reports several measurements. RSRP (Reference Signal Received Power) is the average power of the cell-specific reference signals, measured in dBm, and is the main coverage indicator; values above -80 dBm are excellent and below -110 dBm are poor. RSRQ (Reference Signal Received Quality) relates RSRP to the total received power (RSSI) and reflects load and interference. SINR measures the signal against interference plus noise and drives the choice of modulation and coding scheme. The handset summarises its channel state in the CQI index sent to the eNodeB.

## Link adaptation and MIMO
Link adaptation chooses the modulation and coding scheme of each user according to the reported CQI: the eNodeB selects QPSK, 16QAM, 64QAM or, from Release 12, 256QAM. LTE also supports MIMO with up to 4x4 spatial multiplexing in common deployments, and carrier aggregation in LTE-Advanced combines several component carriers to reach higher peak rates.
