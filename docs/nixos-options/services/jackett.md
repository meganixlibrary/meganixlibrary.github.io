---
title: "services.jackett"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jackett"
license: "MIT"
options: 7
---

# services.jackett

## `services.jackett.enable`

Whether to enable Jackett, API support for your favorite torrent trackers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/jackett.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jackett.nix)

## `services.jackett.package`

The jackett package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jackett
```

**Declared in:** [nixos/modules/services/misc/jackett.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jackett.nix)

## `services.jackett.dataDir`

The directory where Jackett stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/jackett/.config/Jackett"
```

**Declared in:** [nixos/modules/services/misc/jackett.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jackett.nix)

## `services.jackett.group`

Group under which Jackett runs.

**Type:** `string`

**Default:**

```nix
"jackett"
```

**Declared in:** [nixos/modules/services/misc/jackett.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jackett.nix)

## `services.jackett.openFirewall`

Open ports in the firewall for the Jackett web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/jackett.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jackett.nix)

## `services.jackett.port`

Port serving the web interface

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9117
```

**Declared in:** [nixos/modules/services/misc/jackett.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jackett.nix)

## `services.jackett.user`

User account under which Jackett runs.

**Type:** `string`

**Default:**

```nix
"jackett"
```

**Declared in:** [nixos/modules/services/misc/jackett.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jackett.nix)
