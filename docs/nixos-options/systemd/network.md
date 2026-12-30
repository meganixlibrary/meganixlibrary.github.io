---
title: "systemd.network"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.network"
license: "MIT"
options: 52
---

# systemd.network

**Parts of this page:**

- [systemd.network.networks](network/networks.md): 75 options

## `systemd.network.enable`

Whether to enable networkd or not.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.config`

Definition of global systemd network config.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.config.addRouteTablesToIPRoute2`

If true and routeTables are set, then the specified route tables will also be installed into /etc/iproute2/rt_tables.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.config.dhcpV4Config`

Each attribute in this set specifies an option in the `[DHCPv4]` section of the networkd config. See [`networkd.conf(5)`](https://www.freedesktop.org/software/systemd/man/networkd.conf.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DUIDType = "vendor";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.config.dhcpV6Config`

Each attribute in this set specifies an option in the `[DHCPv6]` section of the networkd config. See [`networkd.conf(5)`](https://www.freedesktop.org/software/systemd/man/networkd.conf.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DUIDType = "vendor";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.config.networkConfig`

Each attribute in this set specifies an option in the `[Network]` section of the networkd config. See [`networkd.conf(5)`](https://www.freedesktop.org/software/systemd/man/networkd.conf.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ManageForeignRoutingPolicyRules = false;
  SpeedMeter = true;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.config.routeTables`

Defines route table names as an attrset of name to number. See [`networkd.conf(5)`](https://www.freedesktop.org/software/systemd/man/networkd.conf.html) for details.

**Type:** `attribute set of signed integer`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  foo = 27;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.links`

Definition of systemd network links.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.links.<name>.enable`

Whether to enable this .link unit. It's handled by udev no matter if `systemd-networkd` is enabled or not

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.links.<name>.extraConfig`

Extra configuration append to unit

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.links.<name>.linkConfig`

Each attribute in this set specifies an option in the `[Link]` section of the unit. See [`systemd.link(5)`](https://www.freedesktop.org/software/systemd/man/systemd.link.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MACAddress = "00:ff:ee:aa:cc:dd";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.links.<name>.matchConfig`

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

## `systemd.network.netdevs`

Definition of systemd network devices.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.enable`

Whether to manage network configuration using `systemd-network`.

This also enables [`systemd.network.enable`](#systemdnetworkenable).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.bareUDPConfig`

Each attribute in this set specifies an option in the `[BareUDP]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DestinationPort = 1234;
  EtherType = "ipv4";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.batmanAdvancedConfig`

Each attribute in this set specifies an option in the `[BatmanAdvanced]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GatewayMode = "server";
  RoutingAlgorithm = "batman-v";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.bondConfig`

Each attribute in this set specifies an option in the `[Bond]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Mode = "802.3ad";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.bridgeConfig`

Each attribute in this set specifies an option in the `[Bridge]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  STP = true;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.extraConfig`

Extra configuration append to unit

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.fooOverUDPConfig`

Each attribute in this set specifies an option in the `[FooOverUDP]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Port = 9001;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.geneveConfig`

Each attribute in this set specifies an option in the `[GENEVE]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Id = 1;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.hsrConfig`

Each attribute in this set specifies an option in the `[HSR]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Ports = [
    "eth1"
    "eth2"
  ];
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.ipoibConfig`

Each attribute in this set specifies an option in the `[IPoIB]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PartitionKey = 1;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.ipvlanConfig`

Each attribute in this set specifies an option in the `[IPVLAN]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Flags = "private";
  Mode = "L2";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.ipvtapConfig`

Each attribute in this set specifies an option in the `[IPVTAP]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Flags = "vepa";
  Mode = "L3";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.l2tpConfig`

Each attribute in this set specifies an option in the `[L2TP]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  EncapsulationType = "ip";
  Local = "static";
  PeerTunnelId = 12;
  Remote = "192.168.30.101";
  TunnelId = 10;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.l2tpSessions`

Each item in this array specifies an option in the `[L2TPSession]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Name = "l2tp-sess";
    PeerSessionId = 26;
    SessionId = 25;
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.macsecConfig`

Each attribute in this set specifies an option in the `[MACsec]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Port = 1234;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.macsecReceiveAssociations`

Each item in this array specifies an option in the `[MACsecReceiveAssociation]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    MACAddress = "ab:cd:de:ef:ab:cd";
    Port = 1234;
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.macsecReceiveChannels`

Each item in this array specifies an option in the `[MACsecReceiveChannel]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    MACAddress = "ab:cd:de:ef:ab:cd";
    Port = 1234;
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.macsecTransmitAssociations`

Each item in this array specifies an option in the `[MACsecTransmitAssociation]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    Activate = true;
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.macvlanConfig`

Each attribute in this set specifies an option in the `[MACVLAN]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Mode = "private";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.macvtapConfig`

Each attribute in this set specifies an option in the `[MACVTAP]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Mode = "private";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.matchConfig`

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

## `systemd.network.netdevs.<name>.netdevConfig`

Each attribute in this set specifies an option in the `[Netdev]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Kind = "bridge";
  Name = "mybridge";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.peerConfig`

Each attribute in this set specifies an option in the `[Peer]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Name = "veth2";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.tapConfig`

Each attribute in this set specifies an option in the `[Tap]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  User = "openvpn";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.tunConfig`

Each attribute in this set specifies an option in the `[Tun]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  User = "openvpn";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.tunnelConfig`

Each attribute in this set specifies an option in the `[Tunnel]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Remote = "192.168.1.1";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.vlanConfig`

Each attribute in this set specifies an option in the `[VLAN]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Id = 4;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.vrfConfig`

Each attribute in this set specifies an option in the `[VRF]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details. A detailed explanation about how VRFs work can be found in the [kernel docs](https://www.kernel.org/doc/Documentation/networking/vrf.txt).

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Table = 2342;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.vxcanConfig`

Each attribute in this set specifies an option in the `[VXCAN]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Peer = "vxcanpeer";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.vxlanConfig`

Each attribute in this set specifies an option in the `[VXLAN]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.wireguardConfig`

Each attribute in this set specifies an option in the `[WireGuard]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details. Use `PrivateKeyFile` instead of `PrivateKey`: the nix store is world-readable.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  FirewallMark = 42;
  ListenPort = 51820;
  PrivateKeyFile = "/etc/wireguard/secret.key";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.wireguardPeers`

Each item in this array specifies an option in the `[WireGuardPeer]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details. Use `PresharedKeyFile` instead of `PresharedKey`: the nix store is world-readable.

**Type:** `list of attribute set of (systemd option)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    AllowedIPs = [
      "10.0.0.1/32"
    ];
    Endpoint = "192.168.1.1:51820";
    PersistentKeepalive = 15;
    PresharedKeyFile = "/etc/wireguard/psk.key";
    PublicKey = "27s0OvaBBdHoJYkH9osZpjpgSOVNw+RaKfboT/Sfq0g=";
  }
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.wlanConfig`

Each attribute in this set specifies an option in the `[WLAN]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PhysicalDevice = 0;
  Type = "station";
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.netdevs.<name>.xfrmConfig`

Each attribute in this set specifies an option in the `[Xfrm]` section of the unit. See [`systemd.netdev(5)`](https://www.freedesktop.org/software/systemd/man/systemd.netdev.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  InterfaceId = 1;
}
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.wait-online.enable`

Whether to enable the systemd-networkd-wait-online service.

systemd-networkd-wait-online can timeout and fail if there are no network interfaces available for it to manage. When systemd-networkd is enabled but a different service is responsible for managing the system's internet connection (for example, NetworkManager or connman are used to manage WiFi connections), this service is unnecessary and can be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.wait-online.anyInterface`

Whether to consider the network online when any interface is online, as opposed to all of them. This is useful on portable machines with a wired and a wireless interface, for example.

This is on by default if [`networking.useDHCP`](../networking.md#networkingusedhcp) is enabled.

**Type:** `boolean`

**Default:**

```nix
"config.networking.useDHCP"
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.wait-online.extraArgs`

Extra command-line arguments to pass to systemd-networkd-wait-online. These also affect per-interface `systemd-network-wait-online@` services.

See `systemd-networkd-wait-online.service(8)` for all available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.wait-online.ignoredInterfaces`

Network interfaces to be ignored when deciding if the system is online.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "wg0"
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `systemd.network.wait-online.timeout`

Time to wait for the network to come online, in seconds. Set to 0 to disable.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
120
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)
