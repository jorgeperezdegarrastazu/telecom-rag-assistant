# MPLS and Provider VPNs

## Label switching
Multiprotocol Label Switching (MPLS) forwards packets according to short fixed-length labels instead of performing a longest-prefix IP lookup at every hop. The 32-bit MPLS header contains a 20-bit label, 3 traffic-class bits, a bottom-of-stack flag and a TTL, and sits between the layer-2 and layer-3 headers. Packets belonging to the same Forwarding Equivalence Class (FEC) follow the same Label Switched Path (LSP).

## Routers and label distribution
Label Edge Routers (LERs) at the border of the MPLS domain push a label on ingress and pop it on egress, while Label Switching Routers (LSRs) in the core swap the incoming label for an outgoing one. Labels have only local significance and are distributed with the Label Distribution Protocol (LDP), following the paths computed by the IGP, or with RSVP-TE when explicit traffic-engineered paths are required. With penultimate hop popping, the router before the egress LER removes the outer label to save a lookup.

## BGP/MPLS Layer-3 VPN
In an L3VPN the provider network routes the customer's IP traffic. Each Provider Edge (PE) router keeps a separate Virtual Routing and Forwarding table (VRF) for each customer, so overlapping private address spaces do not conflict. A Route Distinguisher (RD) is prepended to customer prefixes to make them unique (VPNv4 routes), and Route Targets (RTs), carried as extended communities in MP-BGP, control which VRFs import and export each route, which allows hub-and-spoke or extranet topologies. Packets carry two labels: an outer transport label that brings them to the egress PE and an inner VPN label that identifies the VRF.

## VPLS and Layer-2 VPNs
Virtual Private LAN Service (VPLS) emulates an Ethernet switch across the provider network, so geographically separate customer sites appear to be on the same LAN. PE routers learn MAC addresses and interconnect through a full mesh of pseudowires; to avoid loops without running spanning tree, a frame received from a pseudowire is never forwarded to another pseudowire (split horizon). A point-to-point layer-2 circuit is called a VPWS or pseudowire service.
