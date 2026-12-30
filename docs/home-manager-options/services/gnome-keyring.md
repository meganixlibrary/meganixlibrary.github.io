---
title: "services.gnome-keyring"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/gnome-keyring.html"
license: "MIT"
options: 3
---

# services.gnome-keyring

## `services.gnome-keyring.enable`

Whether to enable GNOME Keyring.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/gnome-keyring.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gnome-keyring.nix)

## `services.gnome-keyring.package`

The gnome-keyring package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gnome-keyring
```

**Declared in:** [home-manager/modules/services/gnome-keyring.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gnome-keyring.nix)

## `services.gnome-keyring.components`

The GNOME keyring components to start. If empty then the default set of components will be started.

**Type:** `list of (one of "pkcs11", "secrets", "ssh")`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/gnome-keyring.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gnome-keyring.nix)
