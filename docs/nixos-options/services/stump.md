---
title: "services.stump"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.stump"
license: "MIT"
options: 11
---

# services.stump

## `services.stump.enable`

Whether to enable Stump.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.package`

The stump package to use.

**Type:** `package`

**Default:**

```nix
pkgs.stump
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.configLocation`

Directory used to store the database and configuration files. If it is not the default, the directory has to be created manually such that the stump user is able to read and write to it.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/stump"
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.environment`

Extra configuration environment variables. Refer to the [documentation](https://www.stumpapp.dev/docs/guides/configuration/server-config) for options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  STUMP_VERBOSITY = "2";
}
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.environmentFile`

Path of a file with extra environment variables to be loaded from disk. This file is not added to the nix store, so it can be used to pass secrets to stump. Refer to the [documentation](https://www.stumpapp.dev/docs/guides/configuration/server-config) for options.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/stump"
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.group`

The group stump should run as.

**Type:** `string`

**Default:**

```nix
"stump"
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.ip`

The IP address that Stump will listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.openFirewall`

Whether to open the Stump port in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.port`

The port that Stump will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10001
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.secretFiles`

Attribute set containing paths to files to add to the environment of stump. The files are not added to the nix store, so they can be used to pass secrets to stump. Refer to the [documentation](https://www.stumpapp.dev/docs/guides/configuration/server-config) for options.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  STUMP_OIDC_CLIENT_SECRET = "/run/secrets/stump_client_secret";
}
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)

## `services.stump.user`

The user Stump should run as.

**Type:** `string`

**Default:**

```nix
"stump"
```

**Declared in:** [nixos/modules/services/web-apps/stump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stump.nix)
