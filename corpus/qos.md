# Quality of Service in IP Networks

## Why QoS is needed
IP networks offer best-effort service by default: packets may be delayed, reordered or dropped when queues fill up. Applications have very different needs. Voice over IP tolerates little delay (one-way delay below about 150 ms) and jitter, video streaming needs sustained throughput, and file transfers are elastic. QoS mechanisms classify traffic and treat each class differently to meet these requirements.

## IntServ and DiffServ
Integrated Services (IntServ) reserves resources per flow end to end using RSVP signalling. It offers strong guarantees but every router must keep per-flow state, so it does not scale to the Internet core. Differentiated Services (DiffServ) instead marks each packet with a 6-bit DSCP value in the IP header, and every router applies a per-hop behaviour (PHB) according to the mark, without per-flow state. Classification and marking are done at the network edge, while the core only looks at the DSCP.

## Per-hop behaviours
Expedited Forwarding (EF, DSCP 46) provides low loss, low delay and low jitter and is used for voice; it is normally served by a strict priority queue with a rate limit. Assured Forwarding (AF) defines four classes with three drop precedences each (AF11 to AF43), so that during congestion packets with higher drop precedence are discarded first. The default PHB (DSCP 0) is best effort. Class Selector values keep backward compatibility with the old IP Precedence field.

## Policing and shaping
Traffic conditioning relies on the token bucket, defined by a rate r and a bucket depth b: tokens accumulate at rate r up to b, and a packet may be sent only if enough tokens are available. A policer drops or re-marks packets that exceed the contract, which can cause TCP retransmissions. A shaper buffers excess packets and sends them later, smoothing bursts at the cost of extra delay.

## Queue scheduling and congestion avoidance
Schedulers decide which queue is served next. Strict priority queuing gives the lowest delay to the highest class but can starve the rest. Weighted Fair Queuing (WFQ) and Deficit Round Robin share the link bandwidth in proportion to configured weights. Instead of waiting for the queue to overflow (tail drop), Random Early Detection (RED) and its weighted version WRED drop packets probabilistically as the average queue length grows, signalling TCP senders to slow down and avoiding global synchronisation.
