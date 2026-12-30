---
title: "services.nebula"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nebula"
license: "MIT"
options: 26
---

# services.nebula

## `services.nebula.networks`

Nebula network definitions.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.enable`

Enable or disable this network.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.enableReload`

Enable automatic config reload on config change. This setting is not enabled by default as nix cannot determine if the config change is reloadable. Please refer to the [config reference](https://nebula.defined.net/docs/config/) for documentation on reloadable changes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.package`

The nebula package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nebula
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.ca`

Path to the certificate authority certificate.

**Type:** `absolute path`

**Example:**

```nix
"/etc/nebula/ca.crt"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.cert`

Path to the host certificate.

**Type:** `absolute path`

**Example:**

```nix
"/etc/nebula/host.crt"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.firewall.inbound`

Firewall rules for inbound traffic.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    host = "any";
    port = "any";
    proto = "any";
  }
]
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.firewall.outbound`

Firewall rules for outbound traffic.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    host = "any";
    port = "any";
    proto = "any";
  }
]
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.group`

Group under which the nebula daemon is run for this network.

> **Note:** The group will be created if this config is left to the default value.

**Type:** `string`

**Default:**

```nix
"nebula-‹name›"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.isLighthouse`

Whether this node is a lighthouse.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.isRelay`

Whether this node is a relay.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.key`

Path or reference to the host key.

**Type:** `non-empty string or absolute path`

**Example:**

```nix
"/etc/nebula/host.key"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.lighthouse.dns.enable`

Whether this lighthouse node should serve DNS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.lighthouse.dns.host`

IP address on which nebula lighthouse should serve DNS. 'localhost' is a good default to ensure the service does not listen on public interfaces; use a Nebula address like 10.0.0.5 to make DNS resolution available to nebula hosts only.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.lighthouse.dns.port`

UDP port number for lighthouse DNS server.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5353
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.lighthouses`

List of IPs of lighthouse hosts this node should report to and query from. This should be empty on lighthouse nodes. The IPs should be the lighthouse's Nebula IPs, not their external IPs.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "192.168.100.1"
]
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.listen.host`

IP address to listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.listen.port`

Port number to listen on.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if (config.services.nebula.networks.${name}.isLighthouse ||
    config.services.nebula.networks.${name}.isRelay) then
  4242
else
  0;
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.listen.udpOffloads`

Enables UDP Generic Segmentation Offload (GSO, Linux kernel 4.18+) and Generic Receive Offload (GRO) on the UDP socket(s). Supported from Nebula 1.12, where it defaults to true. null means unset. See: https://nebula.defined.net/docs/config/listen/#listenudp_offloads

**Type:** `null or boolean`

**Default:**

```nix
"true if cfg.package is at least 1.12, else null"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.relays`

List of IPs of relays that this node should allow traffic from.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "192.168.100.1"
]
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.settings`

Nebula configuration. Refer to <https://github.com/slackhq/nebula/blob/master/examples/config.yml> for details on supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  lighthouse.interval = 15;
}
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.staticHostMap`

The static host map defines a set of hosts with fixed IP addresses on the internet (or any network). A host can have multiple fixed IP addresses defined here, and nebula will try each when establishing a tunnel.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "192.168.100.1" = [
    "100.64.22.11:4242"
  ];
}
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.tun.device`

Name of the tun device. Defaults to nebula.\${networkName}.

**Type:** `null or string`

**Default:**

```nix
"nebula.‹name›"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.tun.disable`

When tun is disabled, a lighthouse can be started without a local tun interface (and therefore without root).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.tun.useOffloads`

Enable segment offloading on the tun device. Supported from Nebula 1.12, where it defaults to true. null means unset. See: https://nebula.defined.net/docs/config/tun/#tunuse_offloads

**Type:** `null or boolean`

**Default:**

```nix
"true if cfg.package is at least 1.12, else null"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)

## `services.nebula.networks.<name>.user`

User under which the nebula daemon is run for this network.

> **Note:** A user will be created if this config is left to the default value.

**Type:** `string`

**Default:**

```nix
"nebula-‹name›"
```

**Declared in:** [nixos/modules/services/networking/nebula.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula.nix)
