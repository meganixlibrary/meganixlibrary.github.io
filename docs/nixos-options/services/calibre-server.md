---
title: "services.calibre-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.calibre-server"
license: "MIT"
options: 12
---

# services.calibre-server

## `services.calibre-server.enable`

Whether to enable calibre-server (e-book software).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.package`

The calibre package to use.

**Type:** `package`

**Default:**

```nix
pkgs.calibre
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.auth.enable`

Password based authentication to access the server. See the [calibre-server documentation](https://manual.calibre-ebook.com/generated/en/calibre-server.html#cmdoption-calibre-server-enable-auth) for details.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.auth.mode`

Choose the type of authentication used. Set the HTTP authentication mode used by the server. See the [calibre-server documentation](https://manual.calibre-ebook.com/generated/en/calibre-server.html#cmdoption-calibre-server-auth-mode) for details.

**Type:** `one of "auto", "basic", "digest"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.auth.userDb`

Choose users database file to use for authentication. Make sure users database file is initialized before service startup. See the [calibre-server documentation](https://manual.calibre-ebook.com/server.html#managing-user-accounts-from-the-command-line-only) for details.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.extraFlags`

Extra flags to pass to the calibre-server command. See the [calibre-server documentation](https://manual.calibre-ebook.com/generated/en/calibre-server.html) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.group`

The group under which calibre-server runs.

**Type:** `string`

**Default:**

```nix
"calibre-server"
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.host`

The interface on which to listen for connections. See the [calibre-server documentation](https://manual.calibre-ebook.com/generated/en/calibre-server.html#cmdoption-calibre-server-listen-on) for details.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"::1"
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.libraries`

Make sure each library path is initialized before service startup. The directories of the libraries to serve. They must be readable for the user under which the server runs. See the [calibredb documentation](https://manual.calibre-ebook.com/generated/en/calibredb.html#add) for details.

**Type:** `list of absolute path`

**Default:**

```nix
[
  "/var/lib/calibre-server"
]
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.openFirewall`

Open ports in the firewall for the Calibre Server web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.port`

The port on which to listen for connections. See the [calibre-server documentation](https://manual.calibre-ebook.com/generated/en/calibre-server.html#cmdoption-calibre-server-port) for details.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)

## `services.calibre-server.user`

The user under which calibre-server runs.

**Type:** `string`

**Default:**

```nix
"calibre-server"
```

**Declared in:** [nixos/modules/services/misc/calibre-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/calibre-server.nix)
