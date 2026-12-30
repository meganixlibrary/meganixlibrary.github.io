---
title: "services.policyserv-setup-bot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.policyserv-setup-bot"
license: "MIT"
options: 9
---

# services.policyserv-setup-bot

## `services.policyserv-setup-bot.enable`

Whether to enable policyserv setup bot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/policyserv-setup-bot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv-setup-bot.nix)

## `services.policyserv-setup-bot.package`

The policyserv-setup-bot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.policyserv-setup-bot
```

**Declared in:** [nixos/modules/services/matrix/policyserv-setup-bot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv-setup-bot.nix)

## `services.policyserv-setup-bot.environmentFiles`

Environment files that can be used to pass secrets.

**Type:** `list of path not in the Nix store`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/keys/policyserv-setup-bot.env"
]
```

**Declared in:** [nixos/modules/services/matrix/policyserv-setup-bot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv-setup-bot.nix)

## `services.policyserv-setup-bot.settings`

Environment variables that configure policyserv-setup-bot.

Check the [example](https://github.com/matrix-org/policyserv-setup-bot#docker) for possible variables.

Use the `environmentFiles` option to pass secrets.

**Type:** `open submodule of attribute set of string`

**Declared in:** [nixos/modules/services/matrix/policyserv-setup-bot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv-setup-bot.nix)

## `services.policyserv-setup-bot.settings.POLICYSERV_BASE_URL`

Base URL of your policyserv deployment.

**Type:** `string`

**Example:**

```nix
"https://policyserv.example.org"
```

**Declared in:** [nixos/modules/services/matrix/policyserv-setup-bot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv-setup-bot.nix)

## `services.policyserv-setup-bot.settings.POLICYSERV_EVENT_SIGNING_KEY`

Public event key of your policyserv deployment.

The `policyserv.service` logs the public key on startup.

**Type:** `string`

**Declared in:** [nixos/modules/services/matrix/policyserv-setup-bot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv-setup-bot.nix)

## `services.policyserv-setup-bot.settings.POLICYSERV_SERVER_NAME`

Hostname of your policserv deployment.

**Type:** `string`

**Default:**

```nix
"/var/lib/policyserv-setup-bot"
```

**Declared in:** [nixos/modules/services/matrix/policyserv-setup-bot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv-setup-bot.nix)

## `services.policyserv-setup-bot.settings.SAFETY_TEAM_ROOM_ID`

Room identifier for the management room.

The room must already exist and have a pending invite for the account.

**Type:** `string`

**Example:**

```nix
"!room:example.org"
```

**Declared in:** [nixos/modules/services/matrix/policyserv-setup-bot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv-setup-bot.nix)

## `services.policyserv-setup-bot.settings.STORAGE_PATH`

Path there the bot stores state.

**Type:** `string`

**Default:**

```nix
"/var/lib/policyserv-setup-bot"
```

**Declared in:** [nixos/modules/services/matrix/policyserv-setup-bot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv-setup-bot.nix)
