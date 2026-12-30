---
title: "services.mullvad-vpn"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mullvad-vpn"
license: "MIT"
options: 6
---

# services.mullvad-vpn

## `services.mullvad-vpn.enable`

Whether to enable the Mullvad VPN service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mullvad-vpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mullvad-vpn.nix)

## `services.mullvad-vpn.enableEarlyBootBlocking`

Whether to enable an additional systemd service that ensures that the Mullvad VPN daemon will block all traffic early in the boot process, as opposed to blocking traffic after the network has been set up. Enabling this option matches what upstream Mullvad distributes for their supported distros, but is disabled by default in NixOS as it may conflict with non-Mullvad network configurations. If you do not have a custom network configuration, it is recommended to enable this option in order to prevent network leaks during the boot process.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mullvad-vpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mullvad-vpn.nix)

## `services.mullvad-vpn.enableExcludeWrapper`

Whether to enable the security wrapper the allows the use of `mullvad-exclude`, a command that tunnels a single command directly to the clearnet, bypassing the system-wide VPN. It is recommended to disable this option for security models where privileged (`setuid`) binaries are a concern.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mullvad-vpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mullvad-vpn.nix)

## `services.mullvad-vpn.package`

The mullvad package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mullvad
```

**Declared in:** [nixos/modules/services/networking/mullvad-vpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mullvad-vpn.nix)

## `services.mullvad-vpn.gui.enable`

Whether to enable the Mullvad VPN graphical user interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mullvad-vpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mullvad-vpn.nix)

## `services.mullvad-vpn.gui.package`

The mullvad-vpn package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mullvad-vpn
```

**Declared in:** [nixos/modules/services/networking/mullvad-vpn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mullvad-vpn.nix)
