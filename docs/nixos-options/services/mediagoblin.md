---
title: "services.mediagoblin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mediagoblin"
license: "MIT"
options: 13
---

# services.mediagoblin

## `services.mediagoblin.enable`

Whether to enable MediaGoblin.

After the initial deployment, make sure to add an admin account:

```
mediagoblin-gmg adduser --username admin --email admin@example.com
mediagoblin-gmg makeadmin admin
```

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.package`

The mediagoblin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mediagoblin
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.createDatabaseLocally`

Whether to configure a local postgres database and connect to it.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.domain`

Domain under which mediagoblin will be served.

**Type:** `string`

**Example:**

```nix
"mediagoblin.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.paste.port`

Port under which paste will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6543
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.paste.settings`

Settings which are written into `paste.ini`.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.pluginPackages`

Plugins to add to the environment of MediaGoblin. They still need to be enabled in the config.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.settings`

Settings which are written into `mediagoblin.ini`.

**Type:** `open submodule of anything`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.settings.mediagoblin.allow_registration`

Whether to enable user self registration. This is generally not recommend due to spammers. See [upstream FAQ](https://docs.mediagoblin.org/en/stable/siteadmin/production-deployments.html#should-i-keep-open-registration-enabled).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.settings.mediagoblin.email_debug_mode`

Disable email debug mode to start sending outgoing mails. This requires configuring SMTP settings, see the [upstream docs](https://docs.mediagoblin.org/en/stable/siteadmin/configuration.html#enabling-email-notifications) for details.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.settings.mediagoblin.email_sender_address`

Email address which notices are sent from.

**Type:** `string`

**Example:**

```nix
"noreply@example.org"
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.settings.mediagoblin.plugins`

Plugins to enable. See [upstream docs](https://docs.mediagoblin.org/en/stable/siteadmin/plugins.html) for details. Extra dependencies are automatically enabled.

**Type:** `unspecified value`

**Default:**

```nix
''
  {
    "mediagoblin.plugins.geolocation" = { };
    "mediagoblin.plugins.processing_info" = { };
    "mediagoblin.plugins.basic_auth" = { };
    "mediagoblin.media_types.image" = { };
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)

## `services.mediagoblin.settings.mediagoblin.sql_engine`

Database to use.

**Type:** `string`

**Default:**

```nix
"sqlite:///var/lib/mediagoblin/mediagoblin.db"
```

**Example:**

```nix
"postgresql:///mediagoblin"
```

**Declared in:** [nixos/modules/services/web-apps/mediagoblin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mediagoblin.nix)
