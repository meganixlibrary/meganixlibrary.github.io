---
title: "services.journalbeat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.journalbeat"
license: "MIT"
options: 6
---

# services.journalbeat

## `services.journalbeat.enable`

Whether to enable journalbeat.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/journalbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalbeat.nix)

## `services.journalbeat.package`

The journalbeat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.journalbeat
```

**Declared in:** [nixos/modules/services/logging/journalbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalbeat.nix)

## `services.journalbeat.extraConfig`

Any other configuration options you want to add

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/logging/journalbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalbeat.nix)

## `services.journalbeat.name`

Name of the beat

**Type:** `string`

**Default:**

```nix
"journalbeat"
```

**Declared in:** [nixos/modules/services/logging/journalbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalbeat.nix)

## `services.journalbeat.stateDir`

Directory below `/var/lib/` to store journalbeat's own logs and other data. This directory will be created automatically using systemd's StateDirectory mechanism.

**Type:** `string`

**Default:**

```nix
"journalbeat"
```

**Declared in:** [nixos/modules/services/logging/journalbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalbeat.nix)

## `services.journalbeat.tags`

Tags to place on the shipped log messages

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/logging/journalbeat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journalbeat.nix)
