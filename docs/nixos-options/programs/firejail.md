---
title: "programs.firejail"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.firejail"
license: "MIT"
options: 2
---

# programs.firejail

## `programs.firejail.enable`

Whether to enable firejail, a sandboxing tool for Linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/firejail.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/firejail.nix)

## `programs.firejail.wrappedBinaries`

Wrap the binaries in firejail and place them in the global path.

**Type:** `attribute set of (absolute path or (submodule))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  firefox = {
    executable = "${lib.getBin pkgs.firefox}/bin/firefox";
    profile = "${pkgs.firejail}/etc/firejail/firefox.profile";
  };
  mpv = {
    executable = "${lib.getBin pkgs.mpv}/bin/mpv";
    profile = "${pkgs.firejail}/etc/firejail/mpv.profile";
  };
}
```

**Declared in:** [nixos/modules/programs/firejail.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/firejail.nix)
