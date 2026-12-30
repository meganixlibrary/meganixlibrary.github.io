---
title: "services.zoneminder"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zoneminder"
license: "MIT"
options: 13
---

# services.zoneminder

## `services.zoneminder.enable`

Whether to enable ZoneMinder.

If you intend to run the database locally, you should set `config.services.zoneminder.database.createLocally` to true. Otherwise, when set to `false` (the default), you will have to create the database and database user as well as populate the database yourself. Additionally, you will need to run `zmupdate.pl` yourself when upgrading to a newer version .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.cameras`

Set this to the number of cameras you expect to support.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.database.host`

Hostname hosting the database.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.database.name`

Name of database.

**Type:** `string`

**Default:**

```nix
"zm"
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.database.password`

Username for accessing the database. Not used if `createLocally` is set.

**Type:** `string`

**Default:**

```nix
"zmpass"
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.database.username`

Username for accessing the database.

**Type:** `string`

**Default:**

```nix
"zmuser"
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.extraConfig`

Additional configuration added verbatim to the configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.hostname`

The hostname on which to listen.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.openFirewall`

Open the firewall port(s).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.port`

The port on which to listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8095
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.storageDir`

ZoneMinder can generate quite a lot of data, so in case you don't want to use the default /var/lib/zoneminder, you can override the path here.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/storage/tank"
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)

## `services.zoneminder.webserver`

The webserver to configure for the PHP frontend.

Set it to `none` if you want to configure it yourself. PRs are welcome for support for other web servers.

**Type:** `one of "nginx", "none"`

**Default:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/misc/zoneminder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/zoneminder.nix)
