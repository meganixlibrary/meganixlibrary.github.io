---
title: "services.davfs2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.davfs2"
license: "MIT"
options: 4
---

# services.davfs2

## `services.davfs2.enable`

Whether to enable davfs2.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/davfs2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/davfs2.nix)

## `services.davfs2.davGroup`

The group of the running mount.davfs daemon. Ordinary users must be member of this group in order to mount a davfs2 file system. Value must be given as name, not as numerical id.

**Type:** `string`

**Default:**

```nix
"davfs2"
```

**Declared in:** [nixos/modules/services/network-filesystems/davfs2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/davfs2.nix)

## `services.davfs2.davUser`

When invoked by root the mount.davfs daemon will run as this user. Value must be given as name, not as numerical id.

**Type:** `string`

**Default:**

```nix
"davfs2"
```

**Declared in:** [nixos/modules/services/network-filesystems/davfs2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/davfs2.nix)

## `services.davfs2.settings`

Extra settings appended to the configuration of davfs2. See `davfs2.conf(5)` for available settings.

**Type:** `open submodule of attribute set of attribute set of (boolean or signed integer or string or attribute set of (boolean or signed integer or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  globalSection = {
    proxy = "foo.bar:8080";
    use_locks = false;
  };
  sections = {
    "/media/dav" = {
      use_locks = true;
    };
    "/home/otto/mywebspace" = {
      gui_optimize = true;
    };
  };
}
```

**Declared in:** [nixos/modules/services/network-filesystems/davfs2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/davfs2.nix)
