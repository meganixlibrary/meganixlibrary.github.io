---
title: "services.icecream"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.icecream"
license: "MIT"
options: 21
---

# services.icecream

## `services.icecream.daemon.enable`

Whether to enable Icecream Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.package`

The icecream package to use.

**Type:** `package`

**Default:**

```nix
pkgs.icecream
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.cacheLimit`

Maximum size in Megabytes of cache used to store compile environments of compile clients.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
256
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.extraArgs`

Additional command line parameters.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-v"
]
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.hostname`

Hostname of the daemon in the icecream infrastructure.

Uses the hostname retrieved via uname if set to null.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.maxProcesses`

Maximum number of compile jobs started in parallel for this daemon.

Uses the number of CPUs if set to null.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.netName`

Network name to connect to. A scheduler with the same name needs to be running.

**Type:** `string`

**Default:**

```nix
"ICECREAM"
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.nice`

The level of niceness to use.

**Type:** `integer between -20 and 19 (both inclusive)`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.noRemote`

Prevent jobs from other nodes being scheduled on this daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.openBroadcast`

Whether to automatically open the firewall for scheduler discovery.

**Type:** `boolean`

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.openFirewall`

Whether to automatically open receive port in the firewall.

**Type:** `boolean`

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.schedulerHost`

Explicit scheduler hostname, useful in firewalled environments.

Uses scheduler autodiscovery via broadcast if set to null.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.daemon.user`

User to run the icecream daemon as. Set to root to enable receive of remote compile environments.

**Type:** `string`

**Default:**

```nix
"icecc"
```

**Declared in:** [nixos/modules/services/networking/icecream/daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/daemon.nix)

## `services.icecream.scheduler.enable`

Whether to enable Icecream Scheduler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/icecream/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/scheduler.nix)

## `services.icecream.scheduler.package`

The icecream package to use.

**Type:** `package`

**Default:**

```nix
pkgs.icecream
```

**Declared in:** [nixos/modules/services/networking/icecream/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/scheduler.nix)

## `services.icecream.scheduler.extraArgs`

Additional command line parameters

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-v"
]
```

**Declared in:** [nixos/modules/services/networking/icecream/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/scheduler.nix)

## `services.icecream.scheduler.netName`

Network name for the icecream scheduler.

Uses the default ICECREAM if null.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/icecream/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/scheduler.nix)

## `services.icecream.scheduler.openFirewall`

Whether to automatically open the daemon port in the firewall.

**Type:** `boolean`

**Declared in:** [nixos/modules/services/networking/icecream/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/scheduler.nix)

## `services.icecream.scheduler.openTelnet`

Whether to open the telnet TCP port on 8766.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/icecream/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/scheduler.nix)

## `services.icecream.scheduler.persistentClientConnection`

Whether to prevent clients from connecting to a better scheduler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/icecream/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/scheduler.nix)

## `services.icecream.scheduler.port`

Server port to listen for icecream daemon requests.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8765
```

**Declared in:** [nixos/modules/services/networking/icecream/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/icecream/scheduler.nix)
