---
title: "programs.aria2"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/aria2.html"
license: "MIT"
options: 4
---

# programs.aria2

## `programs.aria2.enable`

Whether to enable aria2.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aria2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aria2.nix)

## `programs.aria2.package`

The aria2 package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.aria2
```

**Declared in:** [home-manager/modules/programs/aria2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aria2.nix)

## `programs.aria2.settings`

Options to add to `aria2.conf` file. See `aria2c(1)` for options.

**Type:** `attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dht-listen-port = 60000;
  ftp-pasv = true;
  listen-port = 60000;
  max-upload-limit = "50K";
  seed-ratio = 1.0;
}
```

**Declared in:** [home-manager/modules/programs/aria2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aria2.nix)

## `programs.aria2.systemd.enable`

Whether to enable Aria2 systemd integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aria2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aria2.nix)
