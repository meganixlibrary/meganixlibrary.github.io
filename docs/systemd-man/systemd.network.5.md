---
title: "systemd.network(5)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
---

# systemd.network(5)

systemd.network — Network configuration

`network.network`

## Parts of this page

- [Description](systemd.network.5/description.md)
- [[Match] Section Options](systemd.network.5/match-section-options.md)
- [[Link] Section Options](systemd.network.5/link-section-options.md)
- [[SR-IOV] Section Options](systemd.network.5/sr-iov-section-options.md)
- [[Network] Section Options](systemd.network.5/network-section-options.md)
- [[Address] Section Options](systemd.network.5/address-section-options.md)
- [[Neighbor] Section Options](systemd.network.5/neighbor-section-options.md)
- [[IPv6AddressLabel] Section Options](systemd.network.5/ipv6addresslabel-section-options.md)
- [[RoutingPolicyRule] Section Options](systemd.network.5/routingpolicyrule-section-options.md)
- [[NextHop] Section Options](systemd.network.5/nexthop-section-options.md)
- [[Route] Section Options](systemd.network.5/route-section-options.md)
- [[DHCPv4] Section Options](systemd.network.5/dhcpv4-section-options.md)
- [[DHCPv6] Section Options](systemd.network.5/dhcpv6-section-options.md)
- [[DHCPPrefixDelegation] Section Options](systemd.network.5/dhcpprefixdelegation-section-options.md)
- [[IPv6AcceptRA] Section Options](systemd.network.5/ipv6acceptra-section-options.md)
- [[DHCPRelay] Section Options](systemd.network.5/dhcprelay-section-options.md)
- [[DHCPServer] Section Options](systemd.network.5/dhcpserver-section-options.md)
- [[DHCPServerStaticLease] Section Options](systemd.network.5/dhcpserverstaticlease-section-options.md)
- [[IPv6SendRA] Section Options](systemd.network.5/ipv6sendra-section-options.md)
- [[IPv6Prefix] Section Options](systemd.network.5/ipv6prefix-section-options.md)
- [[IPv6RoutePrefix] Section Options](systemd.network.5/ipv6routeprefix-section-options.md)
- [[IPv6PREF64Prefix] Section Options](systemd.network.5/ipv6pref64prefix-section-options.md)
- [[Bridge] Section Options](systemd.network.5/bridge-section-options.md)
- [[BridgeFDB] Section Options](systemd.network.5/bridgefdb-section-options.md)
- [[BridgeMDB] Section Options](systemd.network.5/bridgemdb-section-options.md)
- [[LLDP] Section Options](systemd.network.5/lldp-section-options.md)
- [[CAN] Section Options](systemd.network.5/can-section-options.md)
- [[IPoIB] Section Options](systemd.network.5/ipoib-section-options.md)
- [[QDisc] Section Options](systemd.network.5/qdisc-section-options.md)
- [[NetworkEmulator] Section Options](systemd.network.5/networkemulator-section-options.md)
- [[TokenBucketFilter] Section Options](systemd.network.5/tokenbucketfilter-section-options.md)
- [[PIE] Section Options](systemd.network.5/pie-section-options.md)
- [[FlowQueuePIE] Section Options](systemd.network.5/flowqueuepie-section-options.md)
- [[StochasticFairBlue] Section Options](systemd.network.5/stochasticfairblue-section-options.md)
- [[StochasticFairnessQueueing] Section Options](systemd.network.5/stochasticfairnessqueueing-section-options.md)
- [[BFIFO] Section Options](systemd.network.5/bfifo-section-options.md)
- [[PFIFO] Section Options](systemd.network.5/pfifo-section-options.md)
- [[PFIFOHeadDrop] Section Options](systemd.network.5/pfifoheaddrop-section-options.md)
- [[PFIFOFast] Section Options](systemd.network.5/pfifofast-section-options.md)
- [[CAKE] Section Options](systemd.network.5/cake-section-options.md)
- [[ControlledDelay] Section Options](systemd.network.5/controlleddelay-section-options.md)
- [[DeficitRoundRobinScheduler] Section Options](systemd.network.5/deficitroundrobinscheduler-section-options.md)
- [[DeficitRoundRobinSchedulerClass] Section Options](systemd.network.5/deficitroundrobinschedulerclass-section-options.md)
- [[EnhancedTransmissionSelection] Section Options](systemd.network.5/enhancedtransmissionselection-section-options.md)
- [[GenericRandomEarlyDetection] Section Options](systemd.network.5/genericrandomearlydetection-section-options.md)
- [[FairQueueingControlledDelay] Section Options](systemd.network.5/fairqueueingcontrolleddelay-section-options.md)
- [[FairQueueing] Section Options](systemd.network.5/fairqueueing-section-options.md)
- [[TrivialLinkEqualizer] Section Options](systemd.network.5/triviallinkequalizer-section-options.md)
- [[HierarchyTokenBucket] Section Options](systemd.network.5/hierarchytokenbucket-section-options.md)
- [[HierarchyTokenBucketClass] Section Options](systemd.network.5/hierarchytokenbucketclass-section-options.md)
- [[ClassfulMultiQueueing] Section Options](systemd.network.5/classfulmultiqueueing-section-options.md)
- [[BandMultiQueueing] Section Options](systemd.network.5/bandmultiqueueing-section-options.md)
- [[HeavyHitterFilter] Section Options](systemd.network.5/heavyhitterfilter-section-options.md)
- [[QuickFairQueueing] Section Options](systemd.network.5/quickfairqueueing-section-options.md)
- [[QuickFairQueueingClass] Section Options](systemd.network.5/quickfairqueueingclass-section-options.md)
- [[BridgeVLAN] Section Options](systemd.network.5/bridgevlan-section-options.md)
- [[MobileNetwork] Section Options](systemd.network.5/mobilenetwork-section-options.md)
- [Examples](systemd.network.5/examples.md)
- [See Also](systemd.network.5/see-also.md)
