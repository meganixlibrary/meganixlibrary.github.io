---
title: "services.linkwarden"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.linkwarden"
license: "MIT"
options: 18
---

# services.linkwarden

## `services.linkwarden.enable`

Whether to enable Linkwarden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.enableRegistration`

Whether to enable registration for new users.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.package`

The linkwarden package to use.

**Type:** `package`

**Default:**

```nix
pkgs.linkwarden
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.cacheLocation`

Directory used as cache. If it is not the default, the directory has to be created manually such that the linkwarden user is able to read and write to it.

**Type:** `absolute path`

**Default:**

```nix
"/var/cache/linkwarden"
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.database.createLocally`

Whether to enable the automatic creation of the database for Linkwarden..

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.database.host`

Hostname or address of the postgresql server. If an absolute path is given here, it will be interpreted as a unix socket path.

**Type:** `string`

**Default:**

```nix
"/run/postgresql"
```

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.database.name`

The name of the Linkwarden database.

**Type:** `string`

**Default:**

```nix
"linkwarden"
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.database.port`

Port of the postgresql server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.database.user`

The database user for Linkwarden.

**Type:** `string`

**Default:**

```nix
"linkwarden"
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.environment`

Extra configuration environment variables. Refer to the [documentation](https://docs.linkwarden.app/self-hosting/environment-variables) for options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PAGINATION_TAKE_COUNT = "50";
}
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.environmentFile`

Path of a file with extra environment variables to be loaded from disk. This file is not added to the nix store, so it can be used to pass secrets to linkwarden. Refer to the [documentation](https://docs.linkwarden.app/self-hosting/environment-variables) for options.

Linkwarden needs at least a nextauth secret. To set a database password use POSTGRES_PASSWORD:

```
NEXTAUTH_SECRET=<secret>
POSTGRES_PASSWORD=<pass>
```

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/linkwarden"
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.group`

The group Linkwarden should run as.

**Type:** `string`

**Default:**

```nix
"linkwarden"
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.host`

The host that Linkwarden will listen on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.openFirewall`

Whether to open the Linkwarden port in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.port`

The port that Linkwarden will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.secretFiles`

Attribute set containing paths to files to add to the environment of linkwarden. The files are not added to the nix store, so they can be used to pass secrets to linkwarden. Refer to the [documentation](https://docs.linkwarden.app/self-hosting/environment-variables) for options.

Linkwarden needs at least a nextauth secret. To set a database password use POSTGRES_PASSWORD:

```
NEXTAUTH_SECRET=<secret>
POSTGRES_PASSWORD=<pass>
```

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  NEXTAUTH_SECRET = "/run/secrets/linkwarden_secret";
  POSTGRES_PASSWORD = "/run/secrets/linkwarden_postgres_passwd";
}
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.storageLocation`

Directory used to store media files. If it is not the default, the directory has to be created manually such that the linkwarden user is able to read and write to it.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/linkwarden"
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)

## `services.linkwarden.user`

The user Linkwarden should run as.

**Type:** `string`

**Default:**

```nix
"linkwarden"
```

**Declared in:** [nixos/modules/services/web-apps/linkwarden.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkwarden.nix)
