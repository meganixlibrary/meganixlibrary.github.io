---
title: "services.immichframe"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.immichframe"
license: "MIT"
options: 9
---

# services.immichframe

## `services.immichframe.enable`

Whether to enable ImmichFrame.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/immichframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immichframe.nix)

## `services.immichframe.package`

The immichframe package to use.

**Type:** `package`

**Default:**

```nix
pkgs.immichframe
```

**Declared in:** [nixos/modules/services/web-apps/immichframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immichframe.nix)

## `services.immichframe.configSource`

Whether a config file or the database is the source of truth for ImmichFrame's configuration.

The default ("file") allows for purely declarative management of ImmichFrame, but disables the admin UI.

"database" enables the admin UI, but means the values you set in `config.services.immichframe.settings` will only be read the first time ImmichFrame starts. After that, changes must be made through the admin UI.

**Type:** `one of "file", "database"`

**Default:**

```nix
"file"
```

**Declared in:** [nixos/modules/services/web-apps/immichframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immichframe.nix)

## `services.immichframe.port`

The port that ImmichFrame will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/immichframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immichframe.nix)

## `services.immichframe.settings`

Configuration for ImmichFrame. See <https://immichframe.online/docs/getting-started/configuration> for options and defaults.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/immichframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immichframe.nix)

## `services.immichframe.settings.Accounts`

Accounts configuration, multiple are permitted. See <https://immichframe.online/docs/getting-started/configuration>.

**Type:** `list of (open submodule of (JSON value))`

**Declared in:** [nixos/modules/services/web-apps/immichframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immichframe.nix)

## `services.immichframe.settings.Accounts.*.ApiKey`

API key to talk to the Immich server. Warning: it will be world-readable in /nix/store. Consider using `ApiKeyFile` instead.

See <https://immichframe.online/docs/getting-started/configuration#api-key-permissions> for details on what permissions this key needs.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/immichframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immichframe.nix)

## `services.immichframe.settings.Accounts.*.ApiKeyFile`

File containing an API key to talk to the Immich server.

See <https://immichframe.online/docs/getting-started/configuration#api-key-permissions> for details on what permissions this key needs.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/immichframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immichframe.nix)

## `services.immichframe.settings.Accounts.*.ImmichServerUrl`

The URL of your Immich server.

**Type:** `string`

**Example:**

```nix
"http://photos.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/immichframe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immichframe.nix)
