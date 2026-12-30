---
title: "services.odoo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.odoo"
license: "MIT"
options: 9
---

# services.odoo

## `services.odoo.enable`

Whether to enable odoo, an open source ERP and CRM system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/odoo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/odoo.nix)

## `services.odoo.package`

Which package to use for the Odoo instance.

**Type:** `package`

**Related packages:**

- [`pkgs.odoo17`](https://search.nixos.org/packages?show=odoo17&sort=relevance&query=odoo17)
- [`pkgs.odoo18`](https://search.nixos.org/packages?show=odoo18&sort=relevance&query=odoo18)
- [`pkgs.odoo19`](https://search.nixos.org/packages?show=odoo19&sort=relevance&query=odoo19)

**Declared in:** [nixos/modules/services/finance/odoo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/odoo.nix)

## `services.odoo.addons`

Odoo addons.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.odoo_enterprise ]
```

**Declared in:** [nixos/modules/services/finance/odoo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/odoo.nix)

## `services.odoo.autoInit`

Whether to enable automatically initialize the DB.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/odoo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/odoo.nix)

## `services.odoo.autoInitExtraFlags`

Extra flags passed to odoo when run for the first time by autoInit

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "--without-demo=all" ]
```

**Declared in:** [nixos/modules/services/finance/odoo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/odoo.nix)

## `services.odoo.domain`

Domain to host Odoo with nginx

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/finance/odoo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/odoo.nix)

## `services.odoo.settings`

Odoo configuration settings. For more details see <https://www.odoo.com/documentation/15.0/administration/install/deploy.html>

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
options = {
  db_user = "odoo";
  db_password="odoo";
};
```

**Declared in:** [nixos/modules/services/finance/odoo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/odoo.nix)

## `services.odoo.settings.options.proxy_mode`

Enables the use of X-Forwarded-\* headers through Werkzeug’s proxy support. Must be enabled if reverse proxy is used.

**Type:** `boolean`

**Default:**

```nix
"services.odoo.domain != null"
```

**Declared in:** [nixos/modules/services/finance/odoo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/odoo.nix)

## `services.odoo.settings.options.workers`

Values above 0 will enable the multi-processing HTTP server, this should be set for production setups. This needs to be set to >0 for real-time connections in the discuss app. For configuration recommendations see <https://www.odoo.com/documentation/19.0/administration/on_premise/deploy.html#builtin-server>

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/finance/odoo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/odoo.nix)
