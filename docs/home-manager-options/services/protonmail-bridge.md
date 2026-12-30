---
title: "services.protonmail-bridge"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/protonmail-bridge.html"
license: "MIT"
options: 4
---

# services.protonmail-bridge

## `services.protonmail-bridge.enable`

Whether to enable ProtonMail Bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/protonmail-bridge.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/protonmail-bridge.nix)

## `services.protonmail-bridge.package`

The protonmail-bridge package to use.

**Type:** `package`

**Default:**

```nix
pkgs.protonmail-bridge
```

**Declared in:** [home-manager/modules/services/protonmail-bridge.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/protonmail-bridge.nix)

## `services.protonmail-bridge.extraPackages`

List of derivations to place in ProtonMail Bridge's service path.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ pass gnome-keyring ]
```

**Declared in:** [home-manager/modules/services/protonmail-bridge.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/protonmail-bridge.nix)

## `services.protonmail-bridge.logLevel`

Log level of the ProtonMail Bridge service.

If set to null, the service uses its default log level.

**Type:** `null or one of "panic", "fatal", "error", "warn", "info", "debug"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/protonmail-bridge.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/protonmail-bridge.nix)
