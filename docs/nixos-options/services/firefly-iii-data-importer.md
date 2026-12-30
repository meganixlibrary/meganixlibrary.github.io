---
title: "services.firefly-iii-data-importer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.firefly-iii-data-importer"
license: "MIT"
options: 9
---

# services.firefly-iii-data-importer

## `services.firefly-iii-data-importer.enable`

Whether to enable Firefly III Data Importer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii-data-importer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii-data-importer.nix)

## `services.firefly-iii-data-importer.enableNginx`

Whether to enable nginx or not. If enabled, an nginx virtual host will be created for access to firefly-iii data importer. If not enabled, then you may use `${config.services.firefly-iii-data-importer.package}` as your document root in whichever webserver you wish to setup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii-data-importer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii-data-importer.nix)

## `services.firefly-iii-data-importer.package`

The firefly-iii-data-importer package served by php-fpm and the webserver of choice. This option can be used to point the webserver to the correct root. It may also be used to set the package to a different version, say a development version.

**Type:** `package`

**Default:**

```nix
pkgs.firefly-iii-data-importer
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii-data-importer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii-data-importer.nix)

## `services.firefly-iii-data-importer.dataDir`

The place where firefly-iii data importer stores its state.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/firefly-iii-data-importer"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii-data-importer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii-data-importer.nix)

## `services.firefly-iii-data-importer.group`

Group under which firefly-iii-data-importer runs. While this also changes which group has access to the phpfpm socket, changing `services.firefly-iii-data-importer.poolConfig."listen.group"` is preferred.

**Type:** `string`

**Default:**

```nix
"firefly-iii-data-importer"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii-data-importer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii-data-importer.nix)

## `services.firefly-iii-data-importer.poolConfig`

Options for the Firefly III Data Importer PHP pool. See the documentation on \<literal>php-fpm.conf\</literal> for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  "listen.mode" = "0660";
  "listen.owner" = if config.services.firefly-iii-data-importer.enableNginx then config.services.nginx.user else config.services.firefly-iii-data-importer.user;
  "listen.group" = if config.services.firefly-iii-data-importer.enableNginx then config.services.nginx.group else config.services.firefly-iii-data-importer.group;
  "pm" = "dynamic";
  "pm.max_children" = 32;
  "pm.start_servers" = 2;
  "pm.min_spare_servers" = 2;
  "pm.max_spare_servers" = 4;
  "pm.max_requests" = 500;
}
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii-data-importer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii-data-importer.nix)

## `services.firefly-iii-data-importer.settings`

Options for firefly-iii data importer configuration. Refer to <https://github.com/firefly-iii/data-importer/blob/main/.env.example> for details on supported values. All \<option>\_FILE values supported by upstream are supported here.

APP_URL will be the same as `services.firefly-iii-data-importer.virtualHost` if the former is unset in `services.firefly-iii-data-importer.settings`.

**Type:** `open submodule of attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  APP_ENV = "local";
  LOG_CHANNEL = "syslog";
  FIREFLY_III_ACCESS_TOKEN= = "/var/secrets/firefly-iii-access-token.txt";
}
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii-data-importer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii-data-importer.nix)

## `services.firefly-iii-data-importer.user`

User account under which firefly-iii-data-importer runs.

**Type:** `string`

**Default:**

```nix
"firefly-iii-data-importer"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii-data-importer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii-data-importer.nix)

## `services.firefly-iii-data-importer.virtualHost`

The hostname at which you wish firefly-iii-data-importer to be served. If you have enabled nginx using `services.firefly-iii-data-importer.enableNginx` then this will be used.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii-data-importer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii-data-importer.nix)
