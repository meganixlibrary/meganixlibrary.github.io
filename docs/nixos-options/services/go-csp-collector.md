---
title: "services.go-csp-collector"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.go-csp-collector"
license: "MIT"
options: 5
---

# services.go-csp-collector

## `services.go-csp-collector.enable`

Whether to enable go-csp-collector, a content security policy violation collector.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/go-csp-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/go-csp-collector.nix)

## `services.go-csp-collector.package`

The go-csp-collector package to use.

**Type:** `package`

**Default:**

```nix
pkgs.go-csp-collector
```

**Declared in:** [nixos/modules/services/monitoring/go-csp-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/go-csp-collector.nix)

## `services.go-csp-collector.settings`

Settings for go-csp-collector. See <https://github.com/jacobbednarz/go-csp-collector> for supported options.

**Type:** `open submodule of attribute set of (boolean or absolute path or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  debug = true;
  health-check-path = "/health";
}
```

**Declared in:** [nixos/modules/services/monitoring/go-csp-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/go-csp-collector.nix)

## `services.go-csp-collector.settings.output-format`

Define how the violation reports are formatted for output.

**Type:** `one of "text", "json"`

**Default:**

```nix
"text"
```

**Example:**

```nix
"text"
```

**Declared in:** [nixos/modules/services/monitoring/go-csp-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/go-csp-collector.nix)

## `services.go-csp-collector.settings.port`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
8080
```

**Declared in:** [nixos/modules/services/monitoring/go-csp-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/go-csp-collector.nix)
