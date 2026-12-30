---
title: "services.errbot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.errbot"
license: "MIT"
options: 8
---

# services.errbot

## `services.errbot.instances`

Errbot instance configs

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/errbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/errbot.nix)

## `services.errbot.instances.<name>.admins`

List of identifiers of errbot admins.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/errbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/errbot.nix)

## `services.errbot.instances.<name>.backend`

Errbot backend name.

**Type:** `string`

**Default:**

```nix
"XMPP"
```

**Declared in:** [nixos/modules/services/misc/errbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/errbot.nix)

## `services.errbot.instances.<name>.dataDir`

Data directory for errbot instance.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/errbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/errbot.nix)

## `services.errbot.instances.<name>.extraConfig`

String to be appended to the config verbatim

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/errbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/errbot.nix)

## `services.errbot.instances.<name>.identity`

Errbot identity configuration

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/errbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/errbot.nix)

## `services.errbot.instances.<name>.logLevel`

Errbot log level

**Type:** `string`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/misc/errbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/errbot.nix)

## `services.errbot.instances.<name>.plugins`

List of errbot plugin derivations.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/errbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/errbot.nix)
