---
title: "services.mealie"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mealie"
license: "MIT"
options: 9
---

# services.mealie

## `services.mealie.enable`

Whether to enable Mealie, a recipe manager and meal planner.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mealie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mealie.nix)

## `services.mealie.package`

The mealie package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mealie
```

**Declared in:** [nixos/modules/services/web-apps/mealie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mealie.nix)

## `services.mealie.credentialsFile`

File containing credentials used in mealie such as `POSTGRES_PASSWORD` or sensitive LDAP options.

Expects the format of an `EnvironmentFile=`, as described by [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/mealie-credentials.env"
```

**Declared in:** [nixos/modules/services/web-apps/mealie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mealie.nix)

## `services.mealie.database.createLocally`

Configure local PostgreSQL database server for Mealie.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mealie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mealie.nix)

## `services.mealie.extraOptions`

Specifies extra command line arguments to pass to mealie (Gunicorn).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--log-level"
  "debug"
]
```

**Declared in:** [nixos/modules/services/web-apps/mealie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mealie.nix)

## `services.mealie.listenAddress`

Address on which the service should listen.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/mealie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mealie.nix)

## `services.mealie.openFirewall`

Whether to open the port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mealie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mealie.nix)

## `services.mealie.port`

Port on which to serve the Mealie service.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9000
```

**Declared in:** [nixos/modules/services/web-apps/mealie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mealie.nix)

## `services.mealie.settings`

Configuration of the Mealie service.

See [the mealie documentation](https://nightly.mealie.io/documentation/getting-started/installation/backend-config/) for available options and default values.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ALLOW_SIGNUP = "false";
}
```

**Declared in:** [nixos/modules/services/web-apps/mealie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mealie.nix)
