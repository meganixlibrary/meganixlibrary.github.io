---
title: "services.taskchampion-sync-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.taskchampion-sync-server"
license: "MIT"
options: 12
---

# services.taskchampion-sync-server

## `services.taskchampion-sync-server.enable`

Whether to enable TaskChampion Sync Server for Taskwarrior 3.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.package`

The taskchampion-sync-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.taskchampion-sync-server
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.allowClientIds`

Client IDs to allow (can be repeated; if not specified, all clients are allowed)

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.dataDir`

Directory in which to store data

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/taskchampion-sync-server"
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.dynamicUser`

Whether to use dynamic user

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.group`

Unix Group to run the server under

**Type:** `string`

**Default:**

```nix
"taskchampion"
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.host`

Host address on which to serve

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.openFirewall`

Whether to enable Open firewall port for taskchampion-sync-server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.port`

Port on which to serve

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10222
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.snapshot.days`

Target number of days between snapshots

**Type:** `positive integer, meaning >0`

**Default:**

```nix
14
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.snapshot.versions`

Target number of versions between snapshots

**Type:** `positive integer, meaning >0`

**Default:**

```nix
100
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)

## `services.taskchampion-sync-server.user`

Unix User to run the server under

**Type:** `string`

**Default:**

```nix
"taskchampion"
```

**Declared in:** [nixos/modules/services/misc/taskchampion-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskchampion-sync-server.nix)
