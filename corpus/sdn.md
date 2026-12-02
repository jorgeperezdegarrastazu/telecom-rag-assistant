# Software-Defined Networking (SDN) and SD-WAN

## Separation of control and data planes
In traditional networks every router or switch runs its own control plane (routing protocols, spanning tree) tightly coupled to its forwarding hardware. Software-Defined Networking decouples the two: forwarding devices keep only the data plane, while the control logic runs in a logically centralised controller that has a global view of the network. Network behaviour can then be programmed through software instead of configuring each box individually.

## OpenFlow and flow tables
OpenFlow is the best-known southbound protocol between the controller and the switches. An OpenFlow switch contains one or more flow tables. Each flow entry has match fields (such as input port, MAC addresses, VLAN, IP addresses or TCP ports), a priority, counters, timeouts and a set of instructions or actions, for example forward to a port, rewrite a header, send to the controller or drop. When a packet matches no entry, the table-miss entry typically sends it to the controller in a Packet-In message, and the controller may answer by installing a new rule with a Flow-Mod message.

## Controller architecture
The controller exposes a northbound interface, usually a REST API, that applications use to express policies such as load balancing, firewalling or traffic engineering, and talks to the devices through southbound interfaces like OpenFlow, NETCONF or P4Runtime. Examples of controllers are ONOS, OpenDaylight and Ryu. Controllers are deployed as clusters to avoid a single point of failure. Flow rules can be installed reactively, when the first packet of a flow arrives, or proactively, before traffic appears.

## SD-WAN
SD-WAN applies SDN principles to the wide-area network that connects branch offices and data centres. Edge appliances build encrypted overlay tunnels over any transport, such as MPLS, broadband Internet or 4G/5G, and a central orchestrator defines application-aware policies. Traffic is steered per application according to measured latency, jitter and loss on each link, so critical voice traffic can use the best path while bulk traffic uses cheaper Internet links. SD-WAN reduces cost compared with pure MPLS and simplifies the provisioning of new branches with zero-touch deployment.
