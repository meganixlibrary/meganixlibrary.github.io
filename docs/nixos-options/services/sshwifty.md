---
title: "services.sshwifty"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sshwifty"
license: "MIT"
options: 5
---

# services.sshwifty

## `services.sshwifty.enable`

Whether to enable Sshwifty.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/sshwifty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sshwifty.nix)

## `services.sshwifty.package`

The sshwifty package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sshwifty
```

**Declared in:** [nixos/modules/services/web-apps/sshwifty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sshwifty.nix)

## `services.sshwifty.settings`

Configuration for Sshwifty. See [the Sshwifty documentation](https://github.com/nirui/sshwifty/tree/master?tab=readme-ov-file#configuration) for possible options.

**Type:** `JSON value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/sshwifty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sshwifty.nix)

## `services.sshwifty.sharedKeyFile`

Path to a file containing the shared key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/sshwifty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sshwifty.nix)

## `services.sshwifty.socks5PasswordFile`

Path to a file containing the SOCKS5 password.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/sshwifty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sshwifty.nix)
