---
title: "services.plex"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.plex"
license: "MIT"
options: 9
---

# services.plex

## `services.plex.enable`

Whether to enable Plex Media Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/plex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plex.nix)

## `services.plex.package`

The plex package to use. Plex subscribers may wish to use their own package here, pointing to subscriber-only server versions.

**Type:** `package`

**Default:**

```nix
pkgs.plex
```

**Declared in:** [nixos/modules/services/misc/plex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plex.nix)

## `services.plex.accelerationDevices`

A list of device paths to hardware acceleration devices that Plex should have access to. This is useful when transcoding media files. The special value `"*"` will allow all devices.

**Type:** `list of string`

**Default:**

```nix
[
  "*"
]
```

**Example:**

```nix
[
  "/dev/dri/renderD128"
]
```

**Declared in:** [nixos/modules/services/misc/plex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plex.nix)

## `services.plex.dataDir`

The directory where Plex stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/plex"
```

**Declared in:** [nixos/modules/services/misc/plex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plex.nix)

## `services.plex.extraPlugins`

A list of paths to extra plugin bundles to install in Plex's plugin directory. Every time the systemd unit for Plex starts up, all of the symlinks in Plex's plugin directory will be cleared and this module will symlink all of the paths specified here to that directory.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  (builtins.path {
    name = "Audnexus.bundle";
    path = pkgs.fetchFromGitHub {
      owner = "djdembeck";
      repo = "Audnexus.bundle";
      rev = "v0.2.8";
      sha256 = "sha256-IWOSz3vYL7zhdHan468xNc6C/eQ2C2BukQlaJNLXh7E=";
    };
  })
]
```

**Declared in:** [nixos/modules/services/misc/plex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plex.nix)

## `services.plex.extraScanners`

A list of paths to extra scanners to install in Plex's scanners directory.

Every time the systemd unit for Plex starts up, all of the symlinks in Plex's scanners directory will be cleared and this module will symlink all of the paths specified here to that directory.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  (fetchFromGitHub {
    owner = "ZeroQI";
    repo = "Absolute-Series-Scanner";
    rev = "773a39f502a1204b0b0255903cee4ed02c46fde0";
    sha256 = "4l+vpiDdC8L/EeJowUgYyB3JPNTZ1sauN8liFAcK+PY=";
  })
]
```

**Declared in:** [nixos/modules/services/misc/plex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plex.nix)

## `services.plex.group`

Group under which Plex runs.

**Type:** `string`

**Default:**

```nix
"plex"
```

**Declared in:** [nixos/modules/services/misc/plex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plex.nix)

## `services.plex.openFirewall`

Open ports in the firewall for the media server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/plex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plex.nix)

## `services.plex.user`

User account under which Plex runs.

**Type:** `string`

**Default:**

```nix
"plex"
```

**Declared in:** [nixos/modules/services/misc/plex.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plex.nix)
