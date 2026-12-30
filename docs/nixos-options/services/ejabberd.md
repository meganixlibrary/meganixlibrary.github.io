---
title: "services.ejabberd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ejabberd"
license: "MIT"
options: 10
---

# services.ejabberd

## `services.ejabberd.enable`

Whether to enable ejabberd server

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)

## `services.ejabberd.package`

The ejabberd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ejabberd
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)

## `services.ejabberd.configFile`

Configuration file for ejabberd in YAML format

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)

## `services.ejabberd.ctlConfig`

Configuration of ejabberdctl

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)

## `services.ejabberd.group`

Group under which ejabberd is ran

**Type:** `string`

**Default:**

```nix
"ejabberd"
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)

## `services.ejabberd.imagemagick`

Add ImageMagick to server's path; allows for image thumbnailing

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)

## `services.ejabberd.loadDumps`

Configuration dumps that should be loaded on the first startup

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ ./myejabberd.dump ]
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)

## `services.ejabberd.logsDir`

Location of the logfile directory of ejabberd

**Type:** `absolute path`

**Default:**

```nix
"/var/log/ejabberd"
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)

## `services.ejabberd.spoolDir`

Location of the spooldir of ejabberd

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/ejabberd"
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)

## `services.ejabberd.user`

User under which ejabberd is ran

**Type:** `string`

**Default:**

```nix
"ejabberd"
```

**Declared in:** [nixos/modules/services/networking/ejabberd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ejabberd.nix)
