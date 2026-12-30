---
title: "services.komga"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.komga"
license: "MIT"
options: 7
---

# services.komga

## `services.komga.enable`

Whether to enable Komga, a free and open source comics/mangas media server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/komga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/komga.nix)

## `services.komga.group`

Group under which Komga runs.

**Type:** `string`

**Default:**

```nix
"komga"
```

**Declared in:** [nixos/modules/services/web-apps/komga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/komga.nix)

## `services.komga.openFirewall`

Whether to open the firewall for the port in [`services.komga.settings.server.port`](#serviceskomgasettingsserverport).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/komga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/komga.nix)

## `services.komga.settings`

Komga configuration.

See [documentation](https://komga.org/docs/installation/configuration).

**Type:** `open submodule of (YAML 1.1 value)`

**Declared in:** [nixos/modules/services/web-apps/komga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/komga.nix)

## `services.komga.settings.server.port`

The port that Komga will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/komga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/komga.nix)

## `services.komga.stateDir`

State and configuration directory Komga will use.

**Type:** `string`

**Default:**

```nix
"/var/lib/komga"
```

**Declared in:** [nixos/modules/services/web-apps/komga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/komga.nix)

## `services.komga.user`

User account under which Komga runs.

**Type:** `string`

**Default:**

```nix
"komga"
```

**Declared in:** [nixos/modules/services/web-apps/komga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/komga.nix)
