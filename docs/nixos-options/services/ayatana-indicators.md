---
title: "services.ayatana-indicators"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ayatana-indicators"
license: "MIT"
options: 2
---

# services.ayatana-indicators

## `services.ayatana-indicators.enable`

Whether to enable Ayatana Indicators, a continuation of Canonical's Application Indicators .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/ayatana-indicators.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/ayatana-indicators.nix)

## `services.ayatana-indicators.packages`

List of packages containing Ayatana Indicator services that should be brought up by a SystemD "ayatana-indicators" user target.

Packages specified here must have passthru.ayatana-indicators set correctly.

If, how, and where these indicators are displayed will depend on your DE. Which target they will be brought up by depends on the packages' passthru.ayatana-indicators.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ ayatana-indicator-messages ]
```

**Declared in:** [nixos/modules/services/desktops/ayatana-indicators.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/ayatana-indicators.nix)
