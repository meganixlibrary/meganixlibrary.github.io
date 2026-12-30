---
title: "services.riemann-dash"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.riemann-dash"
license: "MIT"
options: 3
---

# services.riemann-dash

## `services.riemann-dash.enable`

Enable the riemann-dash dashboard daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/riemann-dash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann-dash.nix)

## `services.riemann-dash.config`

Contents added to the end of the riemann-dash configuration file.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/monitoring/riemann-dash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann-dash.nix)

## `services.riemann-dash.dataDir`

Location of the riemann-base dir. The dashboard configuration file is is stored to this directory. The directory is created automatically on service start, and owner is set to the riemanndash user.

**Type:** `string`

**Default:**

```nix
"/var/riemann-dash"
```

**Declared in:** [nixos/modules/services/monitoring/riemann-dash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann-dash.nix)
