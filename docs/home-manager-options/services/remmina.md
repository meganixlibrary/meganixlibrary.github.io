---
title: "services.remmina"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/remmina.html"
license: "MIT"
options: 5
---

# services.remmina

## `services.remmina.enable`

Whether to enable Remmina.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/remmina.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/remmina.nix)

## `services.remmina.package`

The remmina package to use.

**Type:** `package`

**Default:**

```nix
pkgs.remmina
```

**Declared in:** [home-manager/modules/services/remmina.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/remmina.nix)

## `services.remmina.addRdpMimeTypeAssoc`

Whether to enable Remmina RDP file open option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/remmina.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/remmina.nix)

## `services.remmina.systemdService.enable`

Whether to enable systemd Remmina service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/remmina.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/remmina.nix)

## `services.remmina.systemdService.startupFlags`

Startup flags documented in the manpage to run at service startup.

**Type:** `list of string`

**Default:**

```nix
[
  "--icon"
]
```

**Declared in:** [home-manager/modules/services/remmina.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/remmina.nix)
