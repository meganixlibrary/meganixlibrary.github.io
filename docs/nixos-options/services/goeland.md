---
title: "services.goeland"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.goeland"
license: "MIT"
options: 4
---

# services.goeland

## `services.goeland.enable`

Whether to enable goeland, an alternative to rss2email.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/goeland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/goeland.nix)

## `services.goeland.schedule`

How often to run goeland, in systemd time format.

**Type:** `string`

**Default:**

```nix
"12h"
```

**Example:**

```nix
"Mon, 00:00:00"
```

**Declared in:** [nixos/modules/services/mail/goeland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/goeland.nix)

## `services.goeland.settings`

Configuration of goeland. See the [example config file](https://github.com/slurdge/goeland/blob/master/cmd/asset/config.default.toml) for the available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/goeland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/goeland.nix)

## `services.goeland.stateDir`

The data directory for goeland where the database will reside if using the unseen filter. If left as the default value this directory will automatically be created before the goeland server starts, otherwise you are responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/goeland"
```

**Declared in:** [nixos/modules/services/mail/goeland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/goeland.nix)
