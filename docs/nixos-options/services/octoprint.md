---
title: "services.octoprint"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.octoprint"
license: "MIT"
options: 10
---

# services.octoprint

## `services.octoprint.enable`

Whether to enable OctoPrint, web interface for 3D printers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)

## `services.octoprint.package`

The octoprint package to use.

**Type:** `package`

**Default:**

```nix
pkgs.octoprint
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)

## `services.octoprint.extraConfig`

Extra options which are added to OctoPrint's YAML configuration file.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)

## `services.octoprint.group`

Group for the daemon.

**Type:** `string`

**Default:**

```nix
"octoprint"
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)

## `services.octoprint.host`

Host to bind OctoPrint to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)

## `services.octoprint.openFirewall`

Open ports in the firewall for OctoPrint.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)

## `services.octoprint.plugins`

Additional plugins to be used. Available plugins are passed through the plugins input.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
plugins: []
```

**Example:**

```nix
plugins: with plugins; [ themeify stlviewer ]
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)

## `services.octoprint.port`

Port to bind OctoPrint to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)

## `services.octoprint.stateDir`

State directory of the daemon.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/octoprint"
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)

## `services.octoprint.user`

User for the daemon.

**Type:** `string`

**Default:**

```nix
"octoprint"
```

**Declared in:** [nixos/modules/services/misc/octoprint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/octoprint.nix)
