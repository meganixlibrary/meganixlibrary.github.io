---
title: "services.perses"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.perses"
license: "MIT"
options: 6
---

# services.perses

## `services.perses.enable`

Whether to enable perses.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/perses.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/perses.nix)

## `services.perses.package`

The perses package to use.

**Type:** `package`

**Default:**

```nix
pkgs.perses
```

**Declared in:** [nixos/modules/services/monitoring/perses.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/perses.nix)

## `services.perses.extraOptions`

Additional options passed to perses daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-web.telemetry-path=/metrics"
]
```

**Declared in:** [nixos/modules/services/monitoring/perses.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/perses.nix)

## `services.perses.listenAddress`

Address to listen on. Empty string will listen on all interfaces.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/perses.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/perses.nix)

## `services.perses.port`

Perses Web interface port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/monitoring/perses.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/perses.nix)

## `services.perses.settings`

Perses settings. See <https://perses.dev/perses/docs/configuration/configuration/> for available options. You can specify secret values in this configuration by setting `somevalue._secret = "/path/to/file"` instead of setting `somevalue` directly.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/perses.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/perses.nix)
