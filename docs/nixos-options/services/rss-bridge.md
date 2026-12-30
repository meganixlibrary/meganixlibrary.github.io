---
title: "services.rss-bridge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rss-bridge"
license: "MIT"
options: 11
---

# services.rss-bridge

## `services.rss-bridge.enable`

Whether to enable rss-bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.package`

The rss-bridge package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rss-bridge
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.config`

Attribute set of arbitrary config options. Please consult the documentation at the [wiki](https://rss-bridge.github.io/rss-bridge/For_Hosts/Custom_Configuration.html) and [sample config](https://github.com/RSS-Bridge/rss-bridge/blob/master/config.default.ini.php) to see a list of available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Example:**

```nix
{
  system.enabled_bridges = [ "*" ];
  error = {
    output = "http";
    report_limit = 5;
  };
  FileCache = {
    enable_purge = true;
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.config.FileCache.path`

Directory where to store cache files (if cache.type = "file").

**Type:** `string`

**Default:**

```nix
${config.services.rss-bridge.dataDir}/cache/
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.config.system.enabled_bridges`

Only enabled bridges are available for feed production

**Type:** `null or string or list of string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.dataDir`

Location in which cache directory will be created. You can put `config.ini.php` in here.

**Type:** `string`

**Default:**

```nix
"/var/lib/rss-bridge"
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.group`

The group under which the web application runs.

**Type:** `string`

**Default:**

```nix
"{option}`config.services.rss-bridge.webserver` or \"rss-bridge\""
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.pool`

Name of phpfpm pool that is used to run web-application. If `null` specified none will be created, otherwise automatically created with default values.

**Type:** `null or string`

**Default:**

```nix
"rss-bridge"
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.user`

The user account under which both the service and the web application run.

**Type:** `string`

**Default:**

```nix
"{option}`config.services.rss-bridge.webserver` or \"rss-bridge\""
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.virtualHost`

Name of the nginx or caddy virtualhost to use and setup. If null, do not setup any virtualhost.

**Type:** `null or string`

**Default:**

```nix
"rss-bridge"
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)

## `services.rss-bridge.webserver`

Type of virtualhost to use and setup. If null, do not setup any virtualhost.

**Type:** `null or one of "nginx", "caddy"`

**Default:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/web-apps/rss-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rss-bridge.nix)
