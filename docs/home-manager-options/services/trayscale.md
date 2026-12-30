---
title: "services.trayscale"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/trayscale.html"
license: "MIT"
options: 3
---

# services.trayscale

## `services.trayscale.enable`

Whether to enable An unofficial GUI wrapper around the Tailscale CLI client..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/trayscale.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/trayscale.nix)

## `services.trayscale.package`

The trayscale package to use.

**Type:** `package`

**Default:**

```nix
pkgs.trayscale
```

**Declared in:** [home-manager/modules/services/trayscale.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/trayscale.nix)

## `services.trayscale.hideWindow`

Whether to hide the trayscale window on startup.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/trayscale.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/trayscale.nix)
