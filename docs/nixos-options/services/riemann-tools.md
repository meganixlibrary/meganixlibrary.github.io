---
title: "services.riemann-tools"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.riemann-tools"
license: "MIT"
options: 3
---

# services.riemann-tools

## `services.riemann-tools.enableHealth`

Enable the riemann-health daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/riemann-tools.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann-tools.nix)

## `services.riemann-tools.extraArgs`

A list of commandline-switches forwarded to a riemann-tool. See for example `riemann-health --help` for available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-p 5555"
  "--timeout=30"
  "--attribute=myattribute=42"
]
```

**Declared in:** [nixos/modules/services/monitoring/riemann-tools.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann-tools.nix)

## `services.riemann-tools.riemannHost`

Address of the host riemann node. Defaults to localhost.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/riemann-tools.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann-tools.nix)
