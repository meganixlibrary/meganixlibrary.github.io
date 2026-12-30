---
title: "services.gocron"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gocron"
license: "MIT"
options: 10
---

# services.gocron

## `services.gocron.enable`

Whether to enable gocron, a task scheduler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)

## `services.gocron.package`

gocron package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gocron
```

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)

## `services.gocron.extraGroups`

Additional groups for the systemd service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "backup"
]
```

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)

## `services.gocron.group`

Unix Group to run the server under

**Type:** `string`

**Default:**

```nix
"gocron"
```

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)

## `services.gocron.hardening`

Configuration for hardening the systemd service.

**Type:** `submodule`

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)

## `services.gocron.hardening.ProtectHome`

Whether to make the home directories inaccessible to the service. See \<link xlink:href="https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#ProtectHome="/> for more details.

**Type:** `string or boolean`

**Default:**

```nix
true
```

**Example:**

```nix
"read-only"
```

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)

## `services.gocron.hardening.ProtectSystem`

Whether to make several system directories inaccessible to the service. See \<link xlink:href="https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#ProtectSystem="/> for more details.

**Type:** `string or boolean`

**Default:**

```nix
true
```

**Example:**

```nix
"full"
```

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)

## `services.gocron.openFirewall`

Whether to open the firewall port to access the web ui.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)

## `services.gocron.settings`

Configuration for gocron, see \<link xlink:href="https://github.com/flohoss/gocron/blob/main/config/config.yaml"/> for supported settings.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)

## `services.gocron.user`

Unix User to run the server under

**Type:** `string`

**Default:**

```nix
"gocron"
```

**Declared in:** [nixos/modules/services/scheduling/gocron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/gocron.nix)
