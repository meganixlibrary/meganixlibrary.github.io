---
title: "services.firewalld"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.firewalld"
license: "MIT"
options: 65
---

# services.firewalld

## `services.firewalld.enable`

Whether to enable FirewallD.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firewalld](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld)

## `services.firewalld.package`

The firewalld package to use.

**Type:** `package`

**Default:**

```nix
pkgs.firewalld
```

**Declared in:** [nixos/modules/services/networking/firewalld](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld)

## `services.firewalld.packages`

Packages providing firewalld zones and other files. Files found in `/lib/firewalld` will be included.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld)

## `services.firewalld.extraArgs`

Extra arguments to pass to FirewallD.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--debug"
]
```

**Declared in:** [nixos/modules/services/networking/firewalld](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld)

## `services.firewalld.services`

firewalld service configuration files. See `firewalld.service(5)`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.description`

Description for the service.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.destination`

Destinations for the service.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.destination.ipv4`

IPv4 destination.

**Type:** `null or string matching the pattern ([0-9]{1,3}\.){3}[0-9]{1,3}(/[0-9]{1,2})?`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.destination.ipv6`

IPv6 destination.

**Type:** `null or string matching the pattern [0-9A-Fa-f:]{3,39}(/[0-9]{1,3})?`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.helpers`

Helpers for the service.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.includes`

Services to include for the service.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.ports`

Ports of the service.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.ports.*.port`

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or (submodule)`

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.ports.*.protocol`

**Type:** `one of "tcp", "udp", "sctp", "dccp"`

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.protocols`

Protocols for the service.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.short`

Short description for the service.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.sourcePorts`

Source ports for the service.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.sourcePorts.*.port`

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or (submodule)`

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.sourcePorts.*.protocol`

**Type:** `one of "tcp", "udp", "sctp", "dccp"`

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.services.<name>.version`

Version of the service.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/service.nix)

## `services.firewalld.settings`

FirewallD config file. See `firewalld.conf(5)`.

**Type:** `open submodule of attribute set of (boolean or non-empty string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.CleanupModulesOnExit`

Whether to unload all firewall-related kernel modules when firewalld stops.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.CleanupOnExit`

Whether to clean up firewall rules when firewalld stops.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.DefaultZone`

Default zone for connections.

**Type:** `non-empty string`

**Default:**

```nix
"public"
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.FirewallBackend`

The firewall backend implementation. This applies to all firewalld primitives. The only exception is direct and passthrough rules which always use the traditional iptables, ip6tables, and ebtables backends.

> **Caution:** The iptables backend is deprecated. It will be removed in a future release.

**Type:** `one of "nftables", "iptables"`

**Default:**

```nix
"nftables"
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.FlushAllOnReload`

Whether to flush all runtime rules on a reload.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.IPv6_rpfilter`

Performs reverse path filtering (RPF) on IPv6 packets as per RFC 3704.

Possible values:

- `"strict"`

  Performs "strict" filtering as per RFC 3704. This check verifies that the in ingress interface is the same interface that would be used to send a packet reply to the source. That is, `ingress == egress`.

- `"loose"`

  Performs "loose" filtering as per RFC 3704. This check only verifies that there is a route back to the source through any interface; even if it's not the same one on which the packet arrived.

- `"strict-forward"`

  This is almost identical to "strict", but does not perform RPF for packets targeted to the host (INPUT).

- `"loose-forward"`

  This is almost identical to "loose", but does not perform RPF for packets targeted to the host (INPUT).

- `"no"`

  RPF is completely disabled.

The rp_filter for IPv4 is controlled using sysctl.

**Type:** `one of "strict", "loose", "strict-forward", "loose-forward", "no"`

**Default:**

```nix
"strict"
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.IndividualCalls`

Whether to use individual -restore calls to apply changes to the firewall. The use of individual calls increases the time that is needed to apply changes and to start the daemon, but is good for debugging as error messages are more specific.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.LogDenied`

Add logging rules right before reject and drop rules in the INPUT, FORWARD and OUTPUT chains for the default rules and also final reject and drop rules in zones for the configured link-layer packet type.

**Type:** `one of "all", "unicast", "broadcast", "multicast", "off"`

**Default:**

```nix
"off"
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.NftablesCounters`

Whether to add a counter to every nftables rule.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.NftablesFlowtable`

This may improve forwarded traffic throughput by enabling nftables flowtable. It is a software fastpath and avoids calling nftables rule evaluation for data packets. Its value is a space separate list of interfaces.

**Type:** `strings concatenated with " "`

**Default:**

```nix
"off"
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.NftablesTableOwner`

If enabled, the generated nftables rule set will be owned exclusively by firewalld. This prevents other entities from mistakenly (or maliciously) modifying firewalld's rule set. If you intend to modify firewalld's rules, set this to `false`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.RFC3964_IPv4`

Whether to filter IPv6 traffic with 6to4 destination addresses that correspond to IPv4 addresses that should not be routed over the public internet.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.ReloadPolicy`

The policy during reload.

**Type:** `one of "DROP", "REJECT", "ACCEPT" or strings concatenated with ","`

**Default:**

```nix
"INPUT:DROP,FORWARD:DROP,OUTPUT:DROP"
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.settings.StrictForwardPorts`

If enabled, the generated destination NAT (DNAT) rules will NOT accept traffic that was DNAT'd by other entities, e.g. docker. Firewalld will be strict and not allow published container ports until they're explicitly allowed via firewalld. If set to `false`, then docker (and podman) integrates seamlessly with firewalld. Published container ports are implicitly allowed.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firewalld/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/settings.nix)

## `services.firewalld.zones`

firewalld zone configuration files. See `firewalld.zone(5)`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dmz = {
    forward = true;
    services = [
      "ssh"
    ];
  };
  external = {
    forward = true;
    masquerade = true;
    services = [
      "ssh"
    ];
  };
  home = {
    forward = true;
    services = [
      "ssh"
      "mdns"
      "samba-client"
      "dhcpv6-client"
    ];
  };
  internal = {
    forward = true;
    services = [
      "ssh"
      "mdns"
      "samba-client"
      "dhcpv6-client"
    ];
  };
  public = {
    forward = true;
    services = [
      "ssh"
      "dhcpv6-client"
    ];
  };
  work = {
    forward = true;
    services = [
      "ssh"
      "dhcpv6-client"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.description`

Description for the zone.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.egressPriority`

Priority for outbound traffic. Lower values have higher priority.

**Type:** `null or 16 bit signed integer; between -32768 and 32767 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.forward`

Whether to enable intra-zone forwarding. When enabled, packets will be forwarded between interfaces or sources within a zone, even if the zone's target is not set to ACCEPT.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.forwardPorts`

Ports to forward in the zone.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.forwardPorts.*.port`

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or (submodule)`

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.forwardPorts.*.protocol`

**Type:** `one of "tcp", "udp", "sctp", "dccp"`

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.forwardPorts.*.to-addr`

Destination IP address.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.forwardPorts.*.to-port`

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive) or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.icmpBlockInversion`

Whether to invert the icmp block handling. Only enabled ICMP types are accepted and all others are rejected in the zone.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.icmpBlocks`

ICMP types to block in the zone.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.ingressPriority`

Priority for inbound traffic. Lower values have higher priority.

**Type:** `null or 16 bit signed integer; between -32768 and 32767 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.interfaces`

Interfaces to bind.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.masquerade`

Whether to enable masquerading in the zone.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.ports`

Ports to allow in the zone.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.ports.*.port`

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or (submodule)`

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.ports.*.protocol`

**Type:** `one of "tcp", "udp", "sctp", "dccp"`

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.protocols`

Protocols to allow in the zone.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.rules`

Rich rules for the zone.

**Type:** `list of XML value`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.services`

Services to allow in the zone.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.short`

Short description for the zone.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.sourcePorts`

Source ports to allow in the zone.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.sourcePorts.*.port`

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or (submodule)`

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.sourcePorts.*.protocol`

**Type:** `one of "tcp", "udp", "sctp", "dccp"`

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.sources`

Source addresses, address ranges, MAC addresses or ipsets to bind.

**Type:** `list of attribute-tagged union with choices: address, ipset, mac`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.sources.*.address`

An IP address or a network IP address with a mask for IPv4 or IPv6. For IPv4, the mask can be a network mask or a plain number. For IPv6 the mask is a plain number. The use of host names is not supported.

**Type:** `non-empty string`

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.sources.*.ipset`

An ipset.

**Type:** `non-empty string`

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.sources.*.mac`

A MAC address.

**Type:** `string matching the pattern ([[:xdigit:]]{2}:){5}[[:xdigit:]]{2}`

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.target`

Action for packets that doesn't match any rules.

**Type:** `one of "ACCEPT", "%%REJECT%%", "DROP"`

**Default:**

```nix
"%%REJECT%%"
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)

## `services.firewalld.zones.<name>.version`

Version of the zone.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/firewalld/zone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firewalld/zone.nix)
