---
title: "services.mihomo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mihomo"
license: "MIT"
options: 7
---

# services.mihomo

## `services.mihomo.enable`

Whether to enable Mihomo, A rule-based proxy in Go.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mihomo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mihomo.nix)

## `services.mihomo.package`

The mihomo package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mihomo
```

**Declared in:** [nixos/modules/services/networking/mihomo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mihomo.nix)

## `services.mihomo.configFile`

Configuration file to use.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/mihomo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mihomo.nix)

## `services.mihomo.extraOpts`

Extra command line options to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/mihomo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mihomo.nix)

## `services.mihomo.processesInfo`

Whether to enable necessary capabilities for rules about process information such as `process-name` .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mihomo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mihomo.nix)

## `services.mihomo.tunMode`

Whether to enable necessary capabilities for Mihomo's systemd service for TUN mode to function properly.

Keep in mind, that you still need to enable TUN mode manually in Mihomo's configuration .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mihomo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mihomo.nix)

## `services.mihomo.webui`

Local web interface to use.

You can also use the following website:

- metacubexd:
  - <https://d.metacubex.one>
  - <https://metacubex.github.io/metacubexd>
  - <https://metacubexd.pages.dev>
- yacd:
  - <https://yacd.haishan.me>
- clash-dashboard:
  - <https://clash.razord.top>

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.metacubexd
```

**Declared in:** [nixos/modules/services/networking/mihomo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mihomo.nix)
