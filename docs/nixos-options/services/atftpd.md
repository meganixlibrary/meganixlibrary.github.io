---
title: "services.atftpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.atftpd"
license: "MIT"
options: 3
---

# services.atftpd

## `services.atftpd.enable`

Whether to enable the atftpd TFTP server. By default, the server binds to address 0.0.0.0.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/atftpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/atftpd.nix)

## `services.atftpd.extraOptions`

Extra command line arguments to pass to atftp.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "--bind-address 192.168.9.1"
  "--verbose=7"
]
```

**Declared in:** [nixos/modules/services/networking/atftpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/atftpd.nix)

## `services.atftpd.root`

Document root directory for the atftpd.

**Type:** `absolute path`

**Default:**

```nix
"/srv/tftp"
```

**Declared in:** [nixos/modules/services/networking/atftpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/atftpd.nix)
