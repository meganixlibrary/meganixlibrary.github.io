---
title: "services.envfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.envfs"
license: "MIT"
options: 3
---

# services.envfs

## `services.envfs.enable`

Fuse filesystem that returns symlinks to executables based on the PATH of the requesting process. This is useful to execute shebangs on NixOS that assume hard coded locations in locations like /bin or /usr/bin etc.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/filesystems/envfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/envfs.nix)

## `services.envfs.package`

Which package to use for the envfs.

**Type:** `package`

**Default:**

```nix
pkgs.envfs
```

**Declared in:** [nixos/modules/tasks/filesystems/envfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/envfs.nix)

## `services.envfs.extraFallbackPathCommands`

Extra commands to run in the package that contains fallback executables in case not other executable is found

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"ln -s $''{pkgs.bash}/bin/bash $out/bash"
```

**Declared in:** [nixos/modules/tasks/filesystems/envfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/envfs.nix)
