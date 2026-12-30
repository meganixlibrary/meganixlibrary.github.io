---
title: "services.legit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.legit"
license: "MIT"
options: 16
---

# services.legit

## `services.legit.enable`

Whether to enable legit git web frontend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.package`

The legit-web package to use.

**Type:** `package`

**Default:**

```nix
pkgs.legit-web
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.group`

Group account under which legit runs.

**Type:** `string`

**Default:**

```nix
"legit"
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings`

The primary legit configuration. See the [sample configuration](https://github.com/icyphox/legit/blob/master/config.yaml) for possible values.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.dirs.static`

Directories where static files are located.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.legit.package}/lib/legit/static"
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.dirs.templates`

Directories where template files are located.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.legit.package}/lib/legit/templates"
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.meta.description`

Website description.

**Type:** `string`

**Default:**

```nix
"git frontend"
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.meta.title`

Website title.

**Type:** `string`

**Default:**

```nix
"legit"
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.repo.ignore`

Repositories to ignore.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.repo.mainBranch`

Main branch to look for.

**Type:** `list of string`

**Default:**

```nix
[
  "main"
  "master"
]
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.repo.readme`

Readme files to look for.

**Type:** `list of string`

**Default:**

```nix
[
  "readme"
  "README"
  "readme.md"
  "README.md"
]
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.repo.scanPath`

Directory where legit will scan for repositories.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/legit"
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.server.host`

Host address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.server.name`

Server name.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.settings.server.port`

Legit port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5555
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)

## `services.legit.user`

User account under which legit runs.

**Type:** `string`

**Default:**

```nix
"legit"
```

**Declared in:** [nixos/modules/services/networking/legit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/legit.nix)
