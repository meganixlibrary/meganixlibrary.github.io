---
title: "systemd.network.networks"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.network.networks"
license: "MIT"
options: 75
part_of: "systemd/network.md"
---

# systemd.network.networks

## `systemd.network.networks`

Definition of systemd networks.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.enable`

Whether to manage network configuration using `systemd-network`.

This also enables [`systemd.network.enable`](../network.md#systemdnetworkenable).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.DHCP`

Whether to enable DHCP on the interfaces matched.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.address`

A list of addresses to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.addresses`

A list of `[Address]` sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Address = "192.168.0.100/24";
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.bandMultiQueueingConfig`

Each attribute in this set specifies an option in the `[BandMultiQueueing]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "root";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.bfifoConfig`

Each attribute in this set specifies an option in the `[BFIFO]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LimitBytes = "20K";
  Parent = "ingress";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.bond`

A list of bond interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.bridge`

A list of bridge interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.bridgeConfig`

Each attribute in this set specifies an option in the `[Bridge]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Cost = 20;
  MulticastFlood = false;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.bridgeFDBs`

A list of BridgeFDB sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Destination = "192.168.100.4";
    MACAddress = "90:e2:ba:43:fc:71";
    VNI = 3600;
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.bridgeMDBs`

A list of BridgeMDB sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    MulticastGroupAddress = "ff02::1:2:3:4";
    VLANId = 10;
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.bridgeVLANs`

A list of BridgeVLAN sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    VLAN = "10-20";
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.cakeConfig`

Each attribute in this set specifies an option in the `[CAKE]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Bandwidth = "40M";
  CompensationMode = "ptm";
  OverheadBytes = 8;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.canConfig`

Each attribute in this set specifies an option in the `[CAN]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.classfulMultiQueueingConfig`

Each attribute in this set specifies an option in the `[ClassfulMultiQueueing]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "root";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.controlledDelayConfig`

Each attribute in this set specifies an option in the `[ControlledDelay]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "ingress";
  TargetSec = "20msec";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.deficitRoundRobinSchedulerClassConfig`

Each attribute in this set specifies an option in the `[DeficitRoundRobinSchedulerClass]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "root";
  QuantumBytes = "300k";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.deficitRoundRobinSchedulerConfig`

Each attribute in this set specifies an option in the `[DeficitRoundRobinScheduler]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "root";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.dhcpPrefixDelegationConfig`

Each attribute in this set specifies an option in the `[DHCPPrefixDelegation]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Announce = true;
  SubnetId = "auto";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.dhcpServerConfig`

Each attribute in this set specifies an option in the `[DHCPServer]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  EmitDNS = false;
  PoolOffset = 50;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.dhcpServerStaticLeases`

A list of DHCPServerStaticLease sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Address = "192.168.1.42";
    MACAddress = "65:43:4a:5b:d8:5f";
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.dhcpV4Config`

Each attribute in this set specifies an option in the `[DHCPv4]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  UseDNS = true;
  UseRoutes = true;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.dhcpV6Config`

Each attribute in this set specifies an option in the `[DHCPv6]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  UseDNS = true;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.dns`

A list of dns servers to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.domains`

A list of domains to pass to the network config.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.enhancedTransmissionSelectionConfig`

Each attribute in this set specifies an option in the `[EnhancedTransmissionSelection]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Bands = 3;
  Parent = "root";
  PriorityMap = "100 200 300";
  QuantumBytes = "300k";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.extraConfig`

Extra configuration append to unit

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.fairQueueingConfig`

Each attribute in this set specifies an option in the `[FairQueueing]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  FlowLimit = 5;
  Parent = "root";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.fairQueueingControlledDelayConfig`

Each attribute in this set specifies an option in the `[FairQueueingControlledDelay]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Flows = 5;
  Parent = "root";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.flowQueuePIEConfig`

Each attribute in this set specifies an option in the `[FlowQueuePIE]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PacketLimit = "3847";
  Parent = "ingress";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.gateway`

A list of gateways to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.genericRandomEarlyDetectionConfig`

Each attribute in this set specifies an option in the `[GenericRandomEarlyDetection]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DefaultVirtualQueue = 3;
  Parent = "root";
  VirtualQueues = 5;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.heavyHitterFilterConfig`

Each attribute in this set specifies an option in the `[HeavyHitterFilter]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PacketLimit = 10000;
  Parent = "root";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.hierarchyTokenBucketClassConfig`

Each attribute in this set specifies an option in the `[HierarchyTokenBucketClass]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "root";
  Rate = "10M";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.hierarchyTokenBucketConfig`

Each attribute in this set specifies an option in the `[HierarchyTokenBucket]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "root";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.ipoIBConfig`

Each attribute in this set specifies an option in the `[IPoIB]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.ipv6AcceptRAConfig`

Each attribute in this set specifies an option in the `[IPv6AcceptRA]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DHCPv6Client = "always";
  UseDNS = true;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.ipv6AddressLabels`

A list of `[IPv6AddressLabel]` sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Label = 0;
    Prefix = "3fff::/20";
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.ipv6PREF64Prefixes`

A list of IPv6PREF64Prefix sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Prefix = "64:ff9b::/96";
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.ipv6Prefixes`

A list of ipv6Prefix sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    AddressAutoconfiguration = true;
    OnLink = true;
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.ipv6RoutePrefixes`

A list of ipv6RoutePrefix sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    LifetimeSec = 3600;
    Route = "fd00::/64";
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.ipv6SendRAConfig`

Each attribute in this set specifies an option in the `[IPv6SendRA]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  EmitDNS = true;
  Managed = true;
  OtherInformation = true;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.ipvlan`

A list of ipvlan interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.linkConfig`

Each attribute in this set specifies an option in the `[Link]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Unmanaged = true;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.lldpConfig`

Each attribute in this set specifies an option in the `[LLDP]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MUDURL = "https://things.example.org/product_abc123/v5";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.macvlan`

A list of macvlan interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.macvtap`

A list of macvtap interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.matchConfig`

Each attribute in this set specifies an option in the `[Match]` section of the unit. See [`systemd.link(5)`](https://www.freedesktop.org/software/systemd/man/systemd.link.html) [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Name = "eth0";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.mobileNetworkConfig`

Each attribute in this set specifies an option in the `[MobileNetwork]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  APN = "access-point-name";
  AllowRoaming = false;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.name`

The name of the network interface to match against.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.neighbors`

A list of `[Neighbor]` sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Address = "192.168.0.100/24";
    LinkLayerAddress = "aa:bb:cc:dd:ee:ff";
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.networkConfig`

Each attribute in this set specifies an option in the `[Network]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Description = "My Network";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.networkEmulatorConfig`

Each attribute in this set specifies an option in the `[NetworkEmulator]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DelaySec = "20msec";
  Parent = "ingress";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.nextHops`

A list of NextHop sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Gateway = "192.168.1.1";
    Id = 10;
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.ntp`

A list of ntp servers to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.pfifoConfig`

Each attribute in this set specifies an option in the `[PFIFO]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PacketLimit = "300";
  Parent = "ingress";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.pfifoFastConfig`

Each attribute in this set specifies an option in the `[PFIFOFast]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "ingress";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.pfifoHeadDropConfig`

Each attribute in this set specifies an option in the `[PFIFOHeadDrop]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PacketLimit = "300";
  Parent = "ingress";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.pieConfig`

Each attribute in this set specifies an option in the `[PIE]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PacketLimit = "3847";
  Parent = "ingress";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.qdiscConfig`

Each attribute in this set specifies an option in the `[QDisc]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "ingress";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.quickFairQueueingConfig`

Each attribute in this set specifies an option in the `[QuickFairQueueing]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "root";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.quickFairQueueingConfigClass`

Each attribute in this set specifies an option in the `[QuickFairQueueingClass]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "root";
  Weight = 133;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.routes`

A list of route sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Gateway = "192.168.0.1";
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.routingPolicyRules`

A list of routing policy rules sections to be added to the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Family = "both";
    IncomingInterface = "eth1";
    Table = 10;
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.sriovConfig`

Each attribute in this set specifies an option in the `[SR-IOV]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  VLANId = 1;
  VirtualFunction = 1;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.stochasticFairBlueConfig`

Each attribute in this set specifies an option in the `[StochasticFairBlue]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PacketLimit = "3847";
  Parent = "ingress";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.stochasticFairnessQueueingConfig`

Each attribute in this set specifies an option in the `[StochasticFairnessQueueing]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "ingress";
  PerturbPeriodSec = "30";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.tokenBucketFilterConfig`

Each attribute in this set specifies an option in the `[TokenBucketFilter]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parent = "ingress";
  Rate = "100k";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.trivialLinkEqualizerConfig`

Each attribute in this set specifies an option in the `[TrivialLinkEqualizer]` section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Id = 0;
  Parent = "root";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.tunnel`

A list of tunnel interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.vlan`

A list of vlan interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.vrf`

A list of vrf interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.vxlan`

A list of vxlan interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.networks.<name>.xfrm`

A list of xfrm interfaces to be added to the network section of the unit. See [`systemd.network(5)`](https://www.freedesktop.org/software/systemd/man/systemd.network.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)
