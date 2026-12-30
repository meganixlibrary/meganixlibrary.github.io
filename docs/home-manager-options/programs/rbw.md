---
title: "programs.rbw"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/rbw.html"
license: "MIT"
options: 8
---

# programs.rbw

## `programs.rbw.enable`

Whether to enable rbw, a CLI Bitwarden client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rbw.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbw.nix)

## `programs.rbw.package`

The rbw package to use. Package providing the `rbw` tool and its `rbw-agent` daemon.

**Type:** `package`

**Default:**

```nix
pkgs.rbw
```

**Declared in:** [home-manager/modules/programs/rbw.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbw.nix)

## `programs.rbw.settings`

rbw configuration, if not defined the configuration will not be managed by Home Manager.

**Type:** `null or (open submodule of (JSON value))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  email = "name@example.com";
  lock_timeout = 300;
  pinentry = pkgs.pinentry-gnome3;
}
```

**Declared in:** [home-manager/modules/programs/rbw.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbw.nix)

## `programs.rbw.settings.base_url`

The base-url for a self-hosted bitwarden installation.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://bitwarden.example.com/"
```

**Declared in:** [home-manager/modules/programs/rbw.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbw.nix)

## `programs.rbw.settings.email`

The email address for your bitwarden account.

**Type:** `string`

**Example:**

```nix
"name@example.com"
```

**Declared in:** [home-manager/modules/programs/rbw.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbw.nix)

## `programs.rbw.settings.identity_url`

The identity url for your bitwarden installation.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://identity.example.com/"
```

**Declared in:** [home-manager/modules/programs/rbw.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbw.nix)

## `programs.rbw.settings.lock_timeout`

The amount of time that your login information should be cached.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
3600
```

**Example:**

```nix
300
```

**Declared in:** [home-manager/modules/programs/rbw.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbw.nix)

## `programs.rbw.settings.pinentry`

Which pinentry interface to use. Beware that `pinentry-gnome3` may not work on non-Gnome systems. You can fix it by adding the following to your system configuration:

```nix
services.dbus.packages = [ pkgs.gcr_3 ];
```

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.pinentry-gnome3
```

**Declared in:** [home-manager/modules/programs/rbw.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbw.nix)
