---
title: "services.pelican-panel"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pelican-panel"
license: "MIT"
options: 15
---

# services.pelican-panel

## `services.pelican-panel.enable`

Whether to enable Pelican Panel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.package`

The pelican-panel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pelican-panel
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.caddy.domain`

URL that caddy serves the panel on

**Type:** `string`

**Default:**

```nix
if (config.services.pelican-panel.domain != null) then
  "${config.services.pelican-panel.domain}:${toString config.services.pelican-panel.port}"
else
  ":${toString config.services.pelican-panel.port}"
```

**Example:**

```nix
:${toString config.pelican-panel.port}
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.database.createLocally`

If set to `true` the database gets created locally. If set to `false`, please set the environment variables according to your needs. See more [here](https://github.com/pelican/panel/blob/main/config/database.php).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.database.type`

Database used by pelican panel.

**Type:** `one of "mariadb", "pgsql"`

**Default:**

```nix
"mariadb"
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.domain`

The URL where the users access the panel. This must be reachable from the wings nodes.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://panel.example.com"
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.environment`

Base Pelican Panel configuration written to the Nix store at eval time as a .env file. Merged with secretEnvironmentFile at runtime, with secrets taking precedence.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.group`

Group under which the Pelican Panel runs.

> **Note:** If left as the default value this group will automatically be created on system activation, otherwise the sysadmin is responsible for ensuring the group exists before the Pelican Panel service starts.

**Type:** `string`

**Default:**

```nix
"pelican"
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.openFirewall`

Whether to enable firewall rules for Pelican.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.phpPackage`

The php package to use.

**Type:** `package`

**Default:**

```nix
config.services.pelican-panel.package.passthru.php
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.port`

The port the webserver listens on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8081
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.secretEnvironmentFile`

Path to a .env file containing secret configuration values. Merged before configuration at runtime so its values take precedence.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.stateDir`

The state directory for Pelican Panel.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/pelican"
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.user`

User account under which the Pelican Panel runs.

> **Note:** If left as the default value this user will automatically be created on system activation, otherwise the sysadmin is responsible for ensuring the user exists before the Pelican Panel service starts.

**Type:** `string`

**Default:**

```nix
"pelican"
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)

## `services.pelican-panel.webserver`

Webserver to serve Pelican Panel with. Set to `none` to configure it yourself.

**Type:** `one of "caddy", "none"`

**Default:**

```nix
"caddy"
```

**Example:**

```nix
"none"
```

**Declared in:** [nixos/modules/services/misc/pelican-panel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-panel.nix)
