# Error Control: FEC, ARQ and Hybrid ARQ

## FEC versus ARQ
There are two strategies to deal with transmission errors. Forward Error Correction (FEC) adds enough redundancy for the receiver to correct errors on its own, without a return channel; it gives constant delay and suits broadcasting and real-time media. Automatic Repeat reQuest (ARQ) only detects errors, typically with a CRC, and asks the sender to retransmit the damaged frames through acknowledgements; it is very reliable and adapts to channel quality, but requires a feedback channel and introduces variable delay.

## Stop-and-wait
In stop-and-wait ARQ the sender transmits one frame and waits for its acknowledgement before sending the next. A timeout triggers a retransmission when the ACK does not arrive, and a 1-bit sequence number distinguishes new frames from duplicates. It is simple but inefficient on links with a long round-trip time: the utilisation is roughly 1 / (1 + 2a), where a is the ratio between propagation delay and frame transmission time, so on a satellite link most of the time is spent waiting.

## Go-back-N
Go-back-N uses a sliding window that lets the sender transmit up to N frames without waiting for acknowledgements. Acknowledgements are cumulative. When a frame is lost or corrupted, the receiver discards all subsequent frames and the sender retransmits the erroneous frame and every frame sent after it. With k-bit sequence numbers the window size must be at most 2^k - 1.

## Selective repeat
In selective repeat only the frames that are actually lost or corrupted are retransmitted, and the receiver buffers out-of-order frames until the gaps are filled. It is the most efficient of the three schemes in noisy channels, at the cost of receive buffers and more complex logic. To avoid ambiguity the window size must not exceed 2^(k-1), half the sequence number space.

## Hybrid ARQ
Hybrid ARQ (HARQ) combines both approaches: data are protected with an FEC code, and retransmissions are requested only when decoding fails. With Chase combining, every retransmission repeats the same coded bits and the receiver combines them, increasing the effective SNR. With incremental redundancy, each retransmission sends new parity bits, lowering the effective code rate. LTE and 5G NR use HARQ with incremental redundancy at the MAC layer, with several parallel stop-and-wait processes to keep the link busy, while RLC provides an additional ARQ layer.
