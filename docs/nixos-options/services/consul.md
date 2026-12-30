---
title: "services.consul"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.consul"
license: "MIT"
options: 17
---

# services.consul

## `services.consul.enable`

Enables the consul daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.package`

The consul package to use.

**Type:** `package`

**Default:**

```nix
pkgs.consul
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.alerts.enable`

Whether to enable consul-alerts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.alerts.package`

The consul-alerts package to use.

**Type:** `package`

**Default:**

```nix
pkgs.consul-alerts
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.alerts.consulAddr`

Consul api listening address

**Type:** `string`

**Default:**

```nix
"localhost:8500"
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.alerts.listenAddr`

Api listening address.

**Type:** `string`

**Default:**

```nix
"localhost:9000"
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.alerts.watchChecks`

Whether to enable check watcher.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.alerts.watchEvents`

Whether to enable event watcher.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.dropPrivileges`

Whether the consul agent should be run as a non-root consul user.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.extraConfig`

Extra configuration options which are serialized to json and added to the config.json file.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.extraConfigFiles`

Additional configuration files to pass to consul NOTE: These will not trigger the service to be restarted when altered.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.forceAddrFamily`

Whether to bind ipv4/ipv6 or both kind of addresses.

**Type:** `one of "any", "ipv4", "ipv6"`

**Default:**

```nix
"any"
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.forceIpv4`

Deprecated: Use consul.forceAddrFamily instead. Whether we should force the interfaces to only pull ipv4 addresses.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.interface.advertise`

The name of the interface to pull the advertise_addr from.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.interface.bind`

The name of the interface to pull the bind_addr from.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.leaveOnStop`

If enabled, causes a leave action to be sent when closing consul. This allows a clean termination of the node, but permanently removes it from the cluster. You probably don't want this option unless you are running a node which going offline in a permanent / semi-permanent fashion.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)

## `services.consul.webUi`

Enables the web interface on the consul http port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/consul.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/consul.nix)
