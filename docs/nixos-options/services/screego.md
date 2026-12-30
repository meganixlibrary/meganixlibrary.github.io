---
title: "services.screego"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.screego"
license: "MIT"
options: 4
---

# services.screego

## `services.screego.enable`

Whether to enable screego screen-sharing server for developers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/screego.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/screego.nix)

## `services.screego.environmentFile`

Environment file (see [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) "EnvironmentFile=" section for the syntax) passed to the service. This option can be used to safely include secrets in the configuration.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/screego-envfile"
```

**Declared in:** [nixos/modules/services/web-apps/screego.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/screego.nix)

## `services.screego.openFirewall`

Open the firewall port(s).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/screego.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/screego.nix)

## `services.screego.settings`

Screego settings passed as Nix attribute set, they will be merged with the defaults. Settings will be passed as environment variables.

See <https://screego.net/#/config> for possible values

**Type:** `attribute set of string`

**Default:**

```nix
{
  SCREEGO_AUTH_MODE = "turn";
  SCREEGO_CLOSE_ROOM_WHEN_OWNER_LEAVES = "true";
  SCREEGO_LOG_LEVEL = "info";
  SCREEGO_SERVER_ADDRESS = "127.0.0.1:5050";
  SCREEGO_SESSION_TIMEOUT_SECONDS = "0";
  SCREEGO_TURN_ADDRESS = "0.0.0.0:3478";
  SCREEGO_TURN_PORT_RANGE = "50000:55000";
}
```

**Example:**

```nix
{
  SCREEGO_EXTERNAL_IP = "dns:example.com";
}
```

**Declared in:** [nixos/modules/services/web-apps/screego.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/screego.nix)
