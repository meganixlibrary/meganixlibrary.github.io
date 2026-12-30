---
title: "services.udp514-journal"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.udp514-journal"
license: "MIT"
options: 4
---

# services.udp514-journal

## `services.udp514-journal.enable`

Whether to enable the udp514-journal systemd socket/service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/udp514-journal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/udp514-journal.nix)

## `services.udp514-journal.package`

The udp514-journal package to use.

**Type:** `package`

**Default:**

```nix
pkgs.udp514-journal
```

**Declared in:** [nixos/modules/services/logging/udp514-journal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/udp514-journal.nix)

## `services.udp514-journal.openFirewall`

Whether to open the port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/udp514-journal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/udp514-journal.nix)

## `services.udp514-journal.port`

Port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
514
```

**Declared in:** [nixos/modules/services/logging/udp514-journal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/udp514-journal.nix)
