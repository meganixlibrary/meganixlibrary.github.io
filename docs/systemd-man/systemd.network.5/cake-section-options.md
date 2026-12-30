---
title: "systemd.network(5): [CAKE] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BCAKE%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [CAKE] Section Options

The [CAKE] section manages the queueing discipline (qdisc) of Common Applications Kept Enhanced (CAKE).

## `Parent=`

Configures the parent Queueing Discipline (qdisc). Takes one of `root`, `clsact`, `ingress` or a class identifier. The class identifier is specified as the major and minor numbers in hexadecimal in the range 0x1–0xffff separated with a colon (`major:minor`). Defaults to `root`.

## `Handle=`

Configures the major number of unique identifier of the qdisc, known as the handle. Takes a hexadecimal number in the range 0x1–0xffff. Defaults to unset.

## `Bandwidth=`

Specifies the shaper bandwidth. When suffixed with K, M, or G, the specified size is parsed as Kilobits, Megabits, or Gigabits, respectively, to the base of 1000. Defaults to unset and kernel's default is used.

Added in version 246.

## `AutoRateIngress=`

Takes a boolean value. Enables automatic capacity estimation based on traffic arriving at this qdisc. This is most likely to be useful with cellular links, which tend to change quality randomly. If this setting is enabled, the `Bandwidth=` setting is used as an initial estimate. Defaults to unset, and the kernel's default is used.

Added in version 250.

## `OverheadBytes=`

Specifies that bytes to be addeded to the size of each packet. Bytes may be negative. Takes an integer in the range -64…256. Defaults to unset and kernel's default is used.

Added in version 246.

## `MPUBytes=`

Rounds each packet (including overhead) up to the specified bytes. Takes an integer in the range 1…256. Defaults to unset and kernel's default is used.

Added in version 250.

## `CompensationMode=`

Takes one of `none`, `atm`, or `ptm`. Specifies the compensation mode for overhead calculation. When `none`, no compensation is taken into account. When `atm`, enables the compensation for ATM cell framing, which is normally found on ADSL links. When `ptm`, enables the compensation for PTM encoding, which is normally found on VDSL2 links and uses a 64b/65b encoding scheme. Defaults to unset and the kernel's default is used.

Added in version 250.

## `UseRawPacketSize=`

Takes a boolean value. When true, the packet size reported by the Linux kernel will be used, instead of the underlying IP packet size. Defaults to unset, and the kernel's default is used.

Added in version 250.

## `FlowIsolationMode=`

CAKE places packets from different flows into different queues, then packets from each queue are delivered fairly. This specifies whether the fairness is based on source address, destination address, individual flows, or any combination of those. The available values are:

- `none`

  The flow isolation is disabled, and all traffic passes through a single queue.

  Added in version 250.

- `src-host`

  Flows are defined only by source address. Equivalent to the `srchost` option for `tc qdisc` command. See also [tc-cake(8)](https://man7.org/linux/man-pages/man8/tc-cake.8.html).

  Added in version 250.

- `dst-host`

  Flows are defined only by destination address. Equivalent to the `dsthost` option for `tc qdisc` command. See also [tc-cake(8)](https://man7.org/linux/man-pages/man8/tc-cake.8.html).

  Added in version 250.

- `hosts`

  Flows are defined by source-destination host pairs. Equivalent to the same option for `tc qdisc` command. See also [tc-cake(8)](https://man7.org/linux/man-pages/man8/tc-cake.8.html).

  Added in version 250.

- `flows`

  Flows are defined by the entire 5-tuple of source address, destination address, transport protocol, source port and destination port. Equivalent to the same option for `tc qdisc` command. See also [tc-cake(8)](https://man7.org/linux/man-pages/man8/tc-cake.8.html).

  Added in version 250.

- `dual-src-host`

  Flows are defined by the 5-tuple (see `flows` in the above), and fairness is applied first over source addresses, then over individual flows. Equivalent to the `dual-srchost` option for `tc qdisc` command. See also [tc-cake(8)](https://man7.org/linux/man-pages/man8/tc-cake.8.html).

  Added in version 250.

- `dual-dst-host`

  Flows are defined by the 5-tuple (see `flows` in the above), and fairness is applied first over destination addresses, then over individual flows. Equivalent to the `dual-dsthost` option for `tc qdisc` command. See also [tc-cake(8)](https://man7.org/linux/man-pages/man8/tc-cake.8.html).

  Added in version 250.

- `triple`

  Flows are defined by the 5-tuple (see `flows`), and fairness is applied over source and destination addresses, and also over individual flows. Equivalent to the `triple-isolate` option for `tc qdisc` command. See also [tc-cake(8)](https://man7.org/linux/man-pages/man8/tc-cake.8.html).

  Added in version 250.

Defaults to unset and the kernel's default is used.

Added in version 250.

## `NAT=`

Takes a boolean value. When true, CAKE performs a NAT lookup before applying flow-isolation rules, to determine the true addresses and port numbers of the packet, to improve fairness between hosts inside the NAT. This has no practical effect when `FlowIsolationMode=` is `none` or `flows`, or if NAT is performed on a different host. Defaults to unset, and the kernel's default is used.

Added in version 250.

## `PriorityQueueingPreset=`

CAKE divides traffic into `tins`, and each tin has its own independent set of flow-isolation queues, bandwidth threshold, and priority. This specifies the preset of tin profiles. The available values are:

- `besteffort`

  Disables priority queueing by placing all traffic in one tin.

  Added in version 250.

- `precedence`

  Enables priority queueing based on the legacy interpretation of TOS `Precedence` field. Use of this preset on the modern Internet is firmly discouraged.

  Added in version 250.

- `diffserv8`

  Enables priority queueing based on the Differentiated Service (`DiffServ`) field with eight tins: Background Traffic, High Throughput, Best Effort, Video Streaming, Low Latency Transactions, Interactive Shell, Minimum Latency, and Network Control.

  Added in version 250.

- `diffserv4`

  Enables priority queueing based on the Differentiated Service (`DiffServ`) field with four tins: Background Traffic, Best Effort, Streaming Media, and Latency Sensitive.

  Added in version 250.

- `diffserv3`

  Enables priority queueing based on the Differentiated Service (`DiffServ`) field with three tins: Background Traffic, Best Effort, and Latency Sensitive.

  Added in version 250.

Defaults to unset, and the kernel's default is used.

Added in version 250.

## `FirewallMark=`

Takes an integer in the range 1…4294967295. When specified, firewall-mark-based overriding of CAKE's tin selection is enabled. Defaults to unset, and the kernel's default is used.

Added in version 250.

## `Wash=`

Takes a boolean value. When true, CAKE clears the DSCP fields, except for ECN bits, of any packet passing through CAKE. Defaults to unset, and the kernel's default is used.

Added in version 250.

## `SplitGSO=`

Takes a boolean value. When true, CAKE will split General Segmentation Offload (GSO) super-packets into their on-the-wire components and dequeue them individually. Defaults to unset, and the kernel's default is used.

Added in version 250.

## `RTTSec=`

Specifies the RTT for the filter. Takes a timespan. Typical values are e.g. 100us for extremely high-performance 10GigE+ networks like datacentre, 1ms for non-WiFi LAN connections, 100ms for typical internet connections. Defaults to unset, and the kernel's default will be used.

Added in version 253.

## `AckFilter=`

Takes a boolean value, or special value `aggressive`. If enabled, ACKs in each flow are queued and redundant ACKs to the upstream are dropped. If yes, the filter will always keep at least two redundant ACKs in the queue, while in `aggressive` mode, it will filter down to a single ACK. This may improve download throughput on links with very asymmetrical rate limits. Defaults to unset, and the kernel's default will be used.

Added in version 253.
