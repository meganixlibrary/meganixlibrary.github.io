---
title: "services.polkit-gnome"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/polkit-gnome.html"
license: "MIT"
options: 2
---

# services.polkit-gnome

## `services.polkit-gnome.enable`

Whether to enable GNOME Policykit Agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/polkit-gnome.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/polkit-gnome.nix)

## `services.polkit-gnome.package`

The polkit_gnome package to use.

**Type:** `package`

**Default:**

```nix
pkgs.polkit_gnome
```

**Declared in:** [home-manager/modules/services/polkit-gnome.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/polkit-gnome.nix)
