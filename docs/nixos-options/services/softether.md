---
title: "services.softether"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.softether"
license: "MIT"
options: 8
---

# services.softether

## `services.softether.enable`

Whether to enable SoftEther VPN services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/softether.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/softether.nix)

## `services.softether.package`

The softether package to use.

**Type:** `package`

**Default:**

```nix
pkgs.softether
```

**Declared in:** [nixos/modules/services/networking/softether.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/softether.nix)

## `services.softether.dataDir`

Data directory for SoftEther VPN.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/softether"
```

**Declared in:** [nixos/modules/services/networking/softether.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/softether.nix)

## `services.softether.vpnbridge.enable`

Whether to enable SoftEther VPN Bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/softether.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/softether.nix)

## `services.softether.vpnclient.enable`

Whether to enable SoftEther VPN Client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/softether.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/softether.nix)

## `services.softether.vpnclient.down`

Shell commands executed when the Virtual Network Adapter(s) is/are shutting down.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/softether.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/softether.nix)

## `services.softether.vpnclient.up`

Shell commands executed when the Virtual Network Adapter(s) is/are starting.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/softether.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/softether.nix)

## `services.softether.vpnserver.enable`

Whether to enable SoftEther VPN Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/softether.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/softether.nix)
