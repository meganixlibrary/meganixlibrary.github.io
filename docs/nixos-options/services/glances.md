---
title: "services.glances"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.glances"
license: "MIT"
options: 5
---

# services.glances

## `services.glances.enable`

Whether to enable Glances.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/glances.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/glances.nix)

## `services.glances.package`

The glances package to use.

**Type:** `package`

**Default:**

```nix
pkgs.glances
```

**Declared in:** [nixos/modules/services/monitoring/glances.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/glances.nix)

## `services.glances.extraArgs`

Extra command-line arguments to pass to glances.

See <https://glances.readthedocs.io/en/latest/cmds.html> for all available options.

**Type:** `list of string`

**Default:**

```nix
[
  "--webserver"
]
```

**Example:**

```nix
[
  "--webserver"
  "--disable-webui"
]
```

**Declared in:** [nixos/modules/services/monitoring/glances.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/glances.nix)

## `services.glances.openFirewall`

Open port in the firewall for glances.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/glances.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/glances.nix)

## `services.glances.port`

Port the server will isten on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
61208
```

**Declared in:** [nixos/modules/services/monitoring/glances.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/glances.nix)
