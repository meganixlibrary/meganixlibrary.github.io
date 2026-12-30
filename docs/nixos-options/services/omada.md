---
title: "services.omada"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.omada"
license: "MIT"
options: 8
---

# services.omada

## `services.omada.enable`

Whether to enable Enable the Omada Software Controller service..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/omada.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/omada.nix)

## `services.omada.package`

The omada-software-controller package to use.

**Type:** `package`

**Default:**

```nix
pkgs.omada-software-controller
```

**Declared in:** [nixos/modules/services/networking/omada.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/omada.nix)

## `services.omada.dataDir`

The path where the Omada Software Controller stores all data. This path must be in sync with the omada-software-controller package (where it is hardcoded during the build in accordance with its own `dataDir` argument).

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/omada"
```

**Declared in:** [nixos/modules/services/networking/omada.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/omada.nix)

## `services.omada.group`

Group under which the Omada Software Controller service runs.

**Type:** `string`

**Default:**

```nix
"omada"
```

**Declared in:** [nixos/modules/services/networking/omada.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/omada.nix)

## `services.omada.openFirewallDevicePorts`

Whether to open the firewall ports required for Omada devices to communicate with the Omada Software Controller (discovery, adoption, management, etc.). This includes the HTTPS ports 8043 and 8044 that adopted devices download firmware images from; 8043 is also the web interface port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/omada.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/omada.nix)

## `services.omada.openFirewallPortalPorts`

Whether to open the firewall ports of the captive portal (8088, 8843). 8088 is shared with the HTTP port of the web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/omada.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/omada.nix)

## `services.omada.openFirewallWebPorts`

Whether to open the firewall ports of the web interface (8043, 8088).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/omada.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/omada.nix)

## `services.omada.user`

User under which the Omada Software Controller service runs.

**Type:** `string`

**Default:**

```nix
"omada"
```

**Declared in:** [nixos/modules/services/networking/omada.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/omada.nix)
