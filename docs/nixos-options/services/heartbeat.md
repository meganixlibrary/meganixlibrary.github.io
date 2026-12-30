---
title: "services.heartbeat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.heartbeat"
license: "MIT"
options: 6
---

# services.heartbeat

## `services.heartbeat.enable`

Whether to enable heartbeat, uptime monitoring.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/heartbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/heartbeat.nix)

## `services.heartbeat.package`

The heartbeat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.heartbeat
```

**Example:**

```nix
heartbeat7
```

**Declared in:** [nixos/modules/services/logging/heartbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/heartbeat.nix)

## `services.heartbeat.extraConfig`

Any other configuration options you want to add

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  heartbeat.monitors:
  - type: http
    urls: ["http://localhost:9200"]
    schedule: '@every 10s'
''
```

**Declared in:** [nixos/modules/services/logging/heartbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/heartbeat.nix)

## `services.heartbeat.name`

Name of the beat

**Type:** `string`

**Default:**

```nix
"heartbeat"
```

**Declared in:** [nixos/modules/services/logging/heartbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/heartbeat.nix)

## `services.heartbeat.stateDir`

The state directory. heartbeat's own logs and other data are stored here.

**Type:** `string`

**Default:**

```nix
"/var/lib/heartbeat"
```

**Declared in:** [nixos/modules/services/logging/heartbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/heartbeat.nix)

## `services.heartbeat.tags`

Tags to place on the shipped log messages

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/logging/heartbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/heartbeat.nix)
