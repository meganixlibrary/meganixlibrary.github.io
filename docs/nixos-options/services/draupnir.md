---
title: "services.draupnir"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.draupnir"
license: "MIT"
options: 10
---

# services.draupnir

## `services.draupnir.enable`

Whether to enable Draupnir, a moderations bot for Matrix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)

## `services.draupnir.package`

The draupnir package to use.

**Type:** `package`

**Default:**

```nix
pkgs.draupnir
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)

## `services.draupnir.secrets.accessToken`

File containing the access token for Draupnir's Matrix account to be used in place of `services.draupnir.settings.accessToken`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)

## `services.draupnir.secrets.pantalaimon.password`

File containing the password for Draupnir's Matrix account when used in conjunction with Pantalaimon to be used in place of `services.draupnir.settings.pantalaimon.password`.

> **Warning:** Take note that upstream has limited Pantalaimon and E2EE support: <https://the-draupnir-project.github.io/draupnir-documentation/bot/encryption> and <https://the-draupnir-project.github.io/draupnir-documentation/shared/dogfood#e2ee-support>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)

## `services.draupnir.secrets.web.synapseHTTPAntispam.authorization`

File containing the secret token when using the Synapse HTTP Antispam module to be used in place of `services.draupnir.settings.web.synapseHTTPAntispam.authorization`.

See <https://the-draupnir-project.github.io/draupnir-documentation/bot/synapse-http-antispam> for details.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)

## `services.draupnir.settings`

Free-form settings written to Draupnir's configuration file. See [Draupnir's default configuration](https://github.com/the-draupnir-project/Draupnir/blob/main/config/default.yaml) for available settings.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  homeserverUrl = "https://matrix.org";
  managementRoom = "#moderators:example.org";

  autojoinOnlyIfManager = true;
  automaticallyRedactForReasons = [ "spam" "advertising" ];
}
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)

## `services.draupnir.settings.dataPath`

The path Draupnir will store its state/data in.

> **Warning:** This option is read-only.

> **Note:** If you want to customize where this data is stored, use a bind mount.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/lib/draupnir"
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)

## `services.draupnir.settings.homeserverUrl`

Base URL of the Matrix homeserver that provides the Client-Server API.

> **Note:** When using Pantalaimon, set this to the Pantalaimon URL and [`services.draupnir.settings.rawHomeserverUrl`](#servicesdraupnirsettingsrawhomeserverurl) to the public URL.

**Type:** `string`

**Example:**

```nix
"https://matrix.org"
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)

## `services.draupnir.settings.managementRoom`

The room ID or alias where moderators can use the bot's functionality.

The bot has no access controls, so anyone in this room can use the bot - secure this room! Do not enable end-to-end encryption for this room, unless set up with Pantalaimon.

> **Warning:** When using a room alias, make sure the alias used is on the local homeserver! This prevents an issue where the control room becomes undefined when the alias can't be resolved.

**Type:** `string`

**Example:**

```nix
"#moderators:example.org"
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)

## `services.draupnir.settings.rawHomeserverUrl`

Public base URL of the Matrix homeserver that provides the Client-Server API when using the Draupnir's [Report forwarding feature](https://the-draupnir-project.github.io/draupnir-documentation/bot/homeserver-administration#report-forwarding).

> **Warning:** When using Pantalaimon, do not set this to the Pantalaimon URL!

**Type:** `string`

**Default:**

```nix
config.services.draupnir.settings.homeserverUrl
```

**Example:**

```nix
"https://matrix.org"
```

**Declared in:** [nixos/modules/services/matrix/draupnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/draupnir.nix)
