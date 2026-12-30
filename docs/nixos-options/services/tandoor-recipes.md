---
title: "services.tandoor-recipes"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tandoor-recipes"
license: "MIT"
options: 8
---

# services.tandoor-recipes

## `services.tandoor-recipes.enable`

Enable Tandoor Recipes.

When started, the Tandoor Recipes database is automatically created if it doesn't exist and updated if the package has changed. Both tasks are achieved by running a Django migration.

A script to manage the instance (by wrapping Django's manage.py) is linked to `/var/lib/tandoor-recipes/tandoor-recipes-manage`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/tandoor-recipes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tandoor-recipes.nix)

## `services.tandoor-recipes.package`

The tandoor-recipes package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tandoor-recipes
```

**Declared in:** [nixos/modules/services/misc/tandoor-recipes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tandoor-recipes.nix)

## `services.tandoor-recipes.address`

Web interface address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/tandoor-recipes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tandoor-recipes.nix)

## `services.tandoor-recipes.database.createLocally`

Configure local PostgreSQL database server for Tandoor Recipes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/tandoor-recipes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tandoor-recipes.nix)

## `services.tandoor-recipes.extraConfig`

Extra tandoor recipes config options.

See [the example dot-env file](https://raw.githubusercontent.com/vabene1111/recipes/master/.env.template) for available options.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ENABLE_SIGNUP = "1";
}
```

**Declared in:** [nixos/modules/services/misc/tandoor-recipes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tandoor-recipes.nix)

## `services.tandoor-recipes.group`

Group under which Tandoor runs.

**Type:** `string`

**Default:**

```nix
"tandoor_recipes"
```

**Declared in:** [nixos/modules/services/misc/tandoor-recipes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tandoor-recipes.nix)

## `services.tandoor-recipes.port`

Web interface port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/tandoor-recipes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tandoor-recipes.nix)

## `services.tandoor-recipes.user`

User account under which Tandoor runs.

**Type:** `string`

**Default:**

```nix
"tandoor_recipes"
```

**Declared in:** [nixos/modules/services/misc/tandoor-recipes.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tandoor-recipes.nix)
