---
title: "services.gnunet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gnunet"
license: "MIT"
options: 9
---

# services.gnunet

## `services.gnunet.enable`

Whether to run the GNUnet daemon. GNUnet is GNU's anonymous peer-to-peer communication and file sharing framework.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/gnunet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gnunet.nix)

## `services.gnunet.package`

The gnunet package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gnunet
```

**Example:**

```nix
gnunet_git
```

**Declared in:** [nixos/modules/services/networking/gnunet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gnunet.nix)

## `services.gnunet.extraOptions`

Additional options that will be copied verbatim in `gnunet.conf`. See [`gnunet.conf(5)`](https://docs.gnunet.org/latest/users/configuration.html) for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/gnunet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gnunet.nix)

## `services.gnunet.fileSharing.quota`

Maximum file system usage (in MiB) for file sharing.

**Type:** `signed integer`

**Default:**

```nix
1024
```

**Declared in:** [nixos/modules/services/networking/gnunet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gnunet.nix)

## `services.gnunet.load.hardNetUpBandwidth`

Hard bandwidth limit (in bits per second) when uploading data.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/gnunet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gnunet.nix)

## `services.gnunet.load.maxNetDownBandwidth`

Maximum bandwidth usage (in bits per second) for GNUnet when downloading data.

**Type:** `signed integer`

**Default:**

```nix
50000
```

**Declared in:** [nixos/modules/services/networking/gnunet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gnunet.nix)

## `services.gnunet.load.maxNetUpBandwidth`

Maximum bandwidth usage (in bits per second) for GNUnet when downloading data.

**Type:** `signed integer`

**Default:**

```nix
50000
```

**Declared in:** [nixos/modules/services/networking/gnunet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gnunet.nix)

## `services.gnunet.tcp.port`

The TCP port for use by GNUnet.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2086
```

**Declared in:** [nixos/modules/services/networking/gnunet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gnunet.nix)

## `services.gnunet.udp.port`

The UDP port for use by GNUnet.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2086
```

**Declared in:** [nixos/modules/services/networking/gnunet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gnunet.nix)
