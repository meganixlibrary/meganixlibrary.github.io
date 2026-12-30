---
title: "programs.password-store"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/password-store.html"
license: "MIT"
options: 3
---

# programs.password-store

## `programs.password-store.enable`

Whether to enable Password store.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/password-store.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/password-store.nix)

## `programs.password-store.package`

The pass package to use. Can be used to specify extensions.

**Type:** `package`

**Default:**

```nix
pkgs.pass
```

**Example:**

```nix
pkgs.pass.withExtensions (exts: [ exts.pass-otp ])
```

**Declared in:** [home-manager/modules/programs/password-store.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/password-store.nix)

## `programs.password-store.settings`

The `pass` environment variables dictionary.

See the "Environment variables" section of `pass(1)` and the extension man pages for more information about the available keys.

**Type:** `attribute set of string`

**Default:**

```nix
if lib.versionAtLeast config.home.stateVersion "25.11" then { } else { PASSWORD_STORE_DIR = "${config.xdg.dataHome}/password-store"; }
```

**Example:**

```nix
{
  PASSWORD_STORE_DIR = "$\{config.xdg.dataHome\}/password-store";
  PASSWORD_STORE_KEY = "12345678";
  PASSWORD_STORE_CLIP_TIME = "60";
}
```

**Declared in:** [home-manager/modules/programs/password-store.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/password-store.nix)
