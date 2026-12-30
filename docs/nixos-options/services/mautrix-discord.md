---
title: "services.mautrix-discord"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mautrix-discord"
license: "MIT"
options: 6
---

# services.mautrix-discord

## `services.mautrix-discord.enable`

Whether to enable Mautrix-Discord, a Matrix-Discord puppeting/relay-bot bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/mautrix-discord.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mautrix-discord.nix)

## `services.mautrix-discord.package`

The mautrix-discord package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mautrix-discord
```

**Declared in:** [nixos/modules/services/matrix/mautrix-discord.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mautrix-discord.nix)

## `services.mautrix-discord.dataDir`

Directory to store the bridge's data.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/mautrix-discord"
```

**Declared in:** [nixos/modules/services/matrix/mautrix-discord.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mautrix-discord.nix)

## `services.mautrix-discord.environmentFile`

File containing environment variables for secret substitution. Variables in the config like `$VARIABLE` will be replaced.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/mautrix-discord.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mautrix-discord.nix)

## `services.mautrix-discord.registerToSynapse`

Whether to add the bridge's app service registration file to `services.matrix-synapse.settings.app_service_config_files`.

**Type:** `boolean`

**Default:**

```nix
config.services.matrix-synapse.enable
```

**Declared in:** [nixos/modules/services/matrix/mautrix-discord.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mautrix-discord.nix)

## `services.mautrix-discord.settings`

`config.yaml` configuration as a Nix attribute set.

Configuration options should match those described in [example-config.yaml](https://github.com/mautrix/discord/blob/main/example-config.yaml).

Secret tokens should be specified using `environmentFile` instead of this world-readable attribute set.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  appservice = {
    address = "http://localhost:29334";
    as_token = "This value is generated when generating the registration";
    bot = {
      avatar = "mxc://maunium.net/nIdEykemnwdisvHbpxflpDlC";
      displayname = "Discord bridge bot";
      username = "discordbot";
    };
    database = {
      type = "sqlite3";
      uri = "file:/var/lib/mautrix-discord/mautrix-discord.db?_txlock=immediate";
    };
    hostname = "0.0.0.0";
    hs_token = "This value is generated when generating the registration";
    id = "discord";
    port = 29334;
  };
  bridge = {
    permissions = {
      "*" = "relay";
    };
  };
  homeserver = {
    address = "";
    domain = "";
  };
  logging = {
    min_level = "info";
    writers = [
      {
        format = "pretty-colored";
        time_format = " ";
        type = "stdout";
      }
    ];
  };
}
```

**Example:**

```nix
{
  homeserver = {
    address = "http://localhost:8008";
    domain = "example.com";
  };

  bridge.permissions = {
    "example.com" = "user";
    "@admin:example.com" = "admin";
  };
}
```

**Declared in:** [nixos/modules/services/matrix/mautrix-discord.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mautrix-discord.nix)
