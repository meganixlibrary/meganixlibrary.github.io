---
title: "services.pulseeffects"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/pulseeffects.html"
license: "MIT"
options: 3
---

# services.pulseeffects

## `services.pulseeffects.enable`

Whether to enable Pulseeffects daemon Note, it is necessary to add

```nix
programs.dconf.enable = true;
```

to your system configuration for the daemon to work correctly.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/pulseeffects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pulseeffects.nix)

## `services.pulseeffects.package`

The pulseeffects-legacy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pulseeffects-legacy
```

**Declared in:** [home-manager/modules/services/pulseeffects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pulseeffects.nix)

## `services.pulseeffects.preset`

Which preset to use when starting pulseeffects. Will likely need to launch pulseeffects to initially create preset.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/pulseeffects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pulseeffects.nix)
