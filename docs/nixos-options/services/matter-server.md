---
title: "services.matter-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.matter-server"
license: "MIT"
options: 6
---

# services.matter-server

## `services.matter-server.enable`

Whether to enable Matter-server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/matter-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matter-server.nix)

## `services.matter-server.package`

The python-matter-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.python-matter-server
```

**Declared in:** [nixos/modules/services/home-automation/matter-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matter-server.nix)

## `services.matter-server.extraArgs`

Attribute set of extra arguments to pass to the matter-server executable. See <https://github.com/home-assistant-libs/python-matter-server?tab=readme-ov-file#running-the-development-server> for options.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/home-automation/matter-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matter-server.nix)

## `services.matter-server.logLevel`

Verbosity of logs from the matter-server

**Type:** `one of "critical", "error", "warning", "info", "debug"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/home-automation/matter-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matter-server.nix)

## `services.matter-server.openFirewall`

Whether to open the port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/home-automation/matter-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matter-server.nix)

## `services.matter-server.port`

Port to expose the matter-server service on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5580
```

**Declared in:** [nixos/modules/services/home-automation/matter-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matter-server.nix)
