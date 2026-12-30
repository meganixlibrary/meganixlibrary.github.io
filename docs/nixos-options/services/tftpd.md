---
title: "services.tftpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tftpd"
license: "MIT"
options: 2
---

# services.tftpd

## `services.tftpd.enable`

Whether to enable tftpd, a Trivial File Transfer Protocol server. The server will be run as an xinetd service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tftpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tftpd.nix)

## `services.tftpd.path`

Where the tftp server files are stored.

**Type:** `absolute path`

**Default:**

```nix
"/srv/tftp"
```

**Declared in:** [nixos/modules/services/networking/tftpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tftpd.nix)
