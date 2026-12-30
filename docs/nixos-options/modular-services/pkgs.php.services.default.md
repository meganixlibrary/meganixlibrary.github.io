---
title: "<imports = [ pkgs.php.services.default ]>"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=%3Cimports%20%3D%20%5B%20pkgs.php.services.default%20%5D%3E"
license: "MIT"
options: 4
---

# \<imports = \[ pkgs.php.services.default \]>

## `<imports = [ pkgs.php.services.default ]>`

This is a [modular service](https://nixos.org/manual/nixos/unstable/#modular-services), which can be imported into a NixOS configuration using the [`system.services`](https://search.nixos.org/options?channel=unstable&show=system.services&query=modular+service) option.

**Type:** `submodule`

## `<imports = [ pkgs.php.services.default ]>.php-fpm.package`

PHP package to use for php-fpm

**Type:** `package`

**Default:**

The PHP package that provided this module.

**Example:**

```nix
php.buildEnv {
  extensions =
    { all, ... }:
    with all;
    [
      imagick
      opcache
    ];
  extraConfig = "memory_limit=256M";
}
```

**Declared in:** [pkgs/development/interpreters/php/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/development/interpreters/php/service.nix)

## `<imports = [ pkgs.php.services.default ]>.php-fpm.settings`

PHP FPM configuration. Refer to [upstream documentation](https://www.php.net/manual/en/install.fpm.configuration.php) for details on supported values.

**Type:** `open submodule of attribute set of (string or signed integer or boolean or (open submodule of attribute set of (string or signed integer or boolean)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  log_level = "debug";
  log_limit = 2048;

  mypool = {
    "user" = "php";
    "group" = "php";
    "listen.owner" = "caddy";
    "listen.group" = "caddy";
    "pm" = "dynamic";
    "pm.max_children" = 75;
    "pm.start_servers" = 10;
    "pm.min_spare_servers" = 5;
    "pm.max_spare_servers" = 20;
    "pm.max_requests" = 500;
  }
}
```

**Declared in:** [pkgs/development/interpreters/php/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/development/interpreters/php/service.nix)

## `<imports = [ pkgs.php.services.default ]>.php-fpm.settings.log_level`

Error log level.

**Type:** `one of "alert", "error", "warning", "notice", "debug"`

**Default:**

```nix
"notice"
```

**Declared in:** [pkgs/development/interpreters/php/service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/development/interpreters/php/service.nix)
