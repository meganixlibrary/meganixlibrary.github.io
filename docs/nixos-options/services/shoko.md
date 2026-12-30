---
title: "services.shoko"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.shoko"
license: "MIT"
options: 5
---

# services.shoko

## `services.shoko.enable`

Whether to enable Shoko.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/shoko.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shoko.nix)

## `services.shoko.package`

The shoko package to use.

**Type:** `package`

**Default:**

```nix
pkgs.shoko
```

**Declared in:** [nixos/modules/services/misc/shoko.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shoko.nix)

## `services.shoko.openFirewall`

Open ports in the firewall for the ShokoAnime api and web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/shoko.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shoko.nix)

## `services.shoko.plugins`

The plugins to install.

Note that if there are plugins installed imperatively when this option is used, they will be deleted.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/shoko.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shoko.nix)

## `services.shoko.webui`

The shoko-webui package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.shoko-webui
```

**Declared in:** [nixos/modules/services/misc/shoko.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shoko.nix)
