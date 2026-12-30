---
title: "services.lorri"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/lorri.html"
license: "MIT"
options: 5
---

# services.lorri

## `services.lorri.enable`

Whether to enable lorri build daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/lorri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/lorri.nix)

## `services.lorri.enableNotifications`

Whether to enable lorri build notifications. Note, this is unsupported on Darwin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/lorri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/lorri.nix)

## `services.lorri.package`

The lorri package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lorri
```

**Declared in:** [home-manager/modules/services/lorri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/lorri.nix)

## `services.lorri.extraEnvVariables`

Extra environment variables to pass to the daemon.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/lorri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/lorri.nix)

## `services.lorri.nixPackage`

Which nix package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nix
```

**Example:**

```nix
pkgs.nixVersions.latest
```

**Declared in:** [home-manager/modules/services/lorri.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/lorri.nix)
