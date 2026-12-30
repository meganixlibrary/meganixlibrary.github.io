---
title: "services.cook-cli"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cook-cli"
license: "MIT"
options: 6
---

# services.cook-cli

## `services.cook-cli.enable`

Whether to enable cook-cli.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/cook-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cook-cli.nix)

## `services.cook-cli.package`

The cook-cli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cook-cli
```

**Declared in:** [nixos/modules/services/web-apps/cook-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cook-cli.nix)

## `services.cook-cli.autoStart`

Whether to start cook-cli server automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/cook-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cook-cli.nix)

## `services.cook-cli.basePath`

Path to the directory cook-cli will look for recipes.

**Type:** `string`

**Default:**

```nix
"/var/lib/cook-cli"
```

**Declared in:** [nixos/modules/services/web-apps/cook-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cook-cli.nix)

## `services.cook-cli.openFirewall`

Whether to open the cook-cli server port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/cook-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cook-cli.nix)

## `services.cook-cli.port`

Which port cook-cli server will use.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9080
```

**Declared in:** [nixos/modules/services/web-apps/cook-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cook-cli.nix)
