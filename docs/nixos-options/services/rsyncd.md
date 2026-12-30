---
title: "services.rsyncd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rsyncd"
license: "MIT"
options: 6
---

# services.rsyncd

## `services.rsyncd.enable`

Whether to enable the rsync daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/rsyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/rsyncd.nix)

## `services.rsyncd.port`

TCP port the daemon will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
873
```

**Declared in:** [nixos/modules/services/network-filesystems/rsyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/rsyncd.nix)

## `services.rsyncd.settings`

Configuration for rsyncd. See `rsyncd.conf(5)`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  globalSection = {
    address = "0.0.0.0";
    gid = "nobody";
    "max connections" = 4;
    uid = "nobody";
    "use chroot" = true;
  };
  sections = {
    cvs = {
      "auth users" = [
        "tridge"
        "susan"
      ];
      comment = "CVS repository (requires authentication)";
      path = "/data/cvs";
      "secrets file" = "/etc/rsyncd.secrets";
    };
    ftp = {
      comment = "whole ftp area";
      path = "/var/ftp/./pub";
    };
  };
}
```

**Declared in:** [nixos/modules/services/network-filesystems/rsyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/rsyncd.nix)

## `services.rsyncd.settings.globalSection`

global section of an INI file (attrs of INI atom (null, bool, int, float or string))

**Type:** `section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/network-filesystems/rsyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/rsyncd.nix)

## `services.rsyncd.settings.sections`

attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/network-filesystems/rsyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/rsyncd.nix)

## `services.rsyncd.socketActivated`

If enabled Rsync will be socket-activated rather than run persistently.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/rsyncd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/rsyncd.nix)
