---
title: "services.pleroma"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pleroma"
license: "MIT"
options: 7
---

# services.pleroma

## `services.pleroma.enable`

Whether to enable pleroma.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pleroma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pleroma.nix)

## `services.pleroma.package`

The pleroma package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pleroma
```

**Declared in:** [nixos/modules/services/networking/pleroma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pleroma.nix)

## `services.pleroma.configs`

Pleroma public configuration.

This list gets appended from left to right into /etc/pleroma/config.exs. Elixir evaluates its configuration imperatively, meaning you can override a setting by appending a new str to this NixOS option list.

*DO NOT STORE ANY PLEROMA SECRET HERE*, use [services.pleroma.secretConfigFile](#servicespleromasecretconfigfile) instead.

This setting is going to be stored in a file part of the Nix store. The Nix store being world-readable, it's not the right place to store any secret

Have a look to Pleroma section in the NixOS manual for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/pleroma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pleroma.nix)

## `services.pleroma.group`

Group account under which pleroma runs.

**Type:** `string`

**Default:**

```nix
"pleroma"
```

**Declared in:** [nixos/modules/services/networking/pleroma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pleroma.nix)

## `services.pleroma.secretConfigFile`

Path to the file containing your secret pleroma configuration.

*DO NOT POINT THIS OPTION TO THE NIX STORE*, the store being world-readable, it'll compromise all your secrets.

**Type:** `string`

**Default:**

```nix
"/var/lib/pleroma/secrets.exs"
```

**Declared in:** [nixos/modules/services/networking/pleroma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pleroma.nix)

## `services.pleroma.stateDir`

Directory where the pleroma service will save the uploads and static files.

**Type:** `string` (read only)

**Default:**

```nix
"/var/lib/pleroma"
```

**Declared in:** [nixos/modules/services/networking/pleroma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pleroma.nix)

## `services.pleroma.user`

User account under which pleroma runs.

**Type:** `string`

**Default:**

```nix
"pleroma"
```

**Declared in:** [nixos/modules/services/networking/pleroma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pleroma.nix)
