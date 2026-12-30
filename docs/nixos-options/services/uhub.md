---
title: "services.uhub"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.uhub"
license: "MIT"
options: 7
---

# services.uhub

## `services.uhub`

Uhub ADC hub instances

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/uhub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/uhub.nix)

## `services.uhub.<name>.enable`

Whether to enable hub instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/uhub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/uhub.nix)

## `services.uhub.<name>.enableTLS`

Whether to enable TLS support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/uhub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/uhub.nix)

## `services.uhub.<name>.plugins`

Uhub plugin configuration.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/uhub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/uhub.nix)

## `services.uhub.<name>.plugins.*.plugin`

Path to plugin file.

**Type:** `absolute path`

**Example:**

```nix
$${pkgs.uhub}/plugins/mod_auth_sqlite.so
```

**Declared in:** [nixos/modules/services/misc/uhub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/uhub.nix)

## `services.uhub.<name>.plugins.*.settings`

Settings specific to this plugin.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  file = "/etc/uhub/users.db";
}
```

**Declared in:** [nixos/modules/services/misc/uhub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/uhub.nix)

## `services.uhub.<name>.settings`

Configuration of uhub. See <https://www.uhub.org/doc/config.php> for a list of options.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  hub_description = "Yet another ADC hub";
  hub_name = "My Public Hub";
  max_users = 150;
  server_bind_addr = "any";
  server_port = 1511;
}
```

**Declared in:** [nixos/modules/services/misc/uhub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/uhub.nix)
