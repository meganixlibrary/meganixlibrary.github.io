---
title: "services.bepasty"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bepasty"
license: "MIT"
options: 9
---

# services.bepasty

## `services.bepasty.enable`

Whether to enable bepasty, a binary pastebin server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/bepasty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bepasty.nix)

## `services.bepasty.servers`

configure a number of bepasty servers which will be started with gunicorn.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/bepasty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bepasty.nix)

## `services.bepasty.servers.<name>.bind`

Bind address to be used for this server.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:8000"
```

**Example:**

```nix
"0.0.0.0:8000"
```

**Declared in:** [nixos/modules/services/misc/bepasty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bepasty.nix)

## `services.bepasty.servers.<name>.dataDir`

Path to the directory where the pastes will be saved to

**Type:** `string`

**Default:**

```nix
"/var/lib/bepasty/data"
```

**Declared in:** [nixos/modules/services/misc/bepasty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bepasty.nix)

## `services.bepasty.servers.<name>.defaultPermissions`

default permissions for all unauthenticated accesses.

**Type:** `string`

**Default:**

```nix
"read"
```

**Example:**

```nix
"read,create,delete"
```

**Declared in:** [nixos/modules/services/misc/bepasty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bepasty.nix)

## `services.bepasty.servers.<name>.extraConfig`

Extra configuration for bepasty server to be appended on the configuration. see <https://bepasty-server.readthedocs.org/en/latest/quickstart.html#configuring-bepasty> for all options.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  PERMISSIONS = {
    'myadminsecret': 'admin,list,create,read,delete',
  }
  MAX_ALLOWED_FILE_SIZE = 5 * 1000 * 1000
''
```

**Declared in:** [nixos/modules/services/misc/bepasty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bepasty.nix)

## `services.bepasty.servers.<name>.secretKey`

server secret for safe session cookies, must be set.

Warning: this secret is stored in the WORLD-READABLE Nix store!

It's recommended to use `secretKeyFile` which takes precedence over `secretKey`.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/bepasty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bepasty.nix)

## `services.bepasty.servers.<name>.secretKeyFile`

A file that contains the server secret for safe session cookies, must be set.

`secretKeyFile` takes precedence over `secretKey`.

Warning: when `secretKey` is non-empty `secretKeyFile` defaults to a file in the WORLD-READABLE Nix store containing that secret.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/bepasty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bepasty.nix)

## `services.bepasty.servers.<name>.workDir`

Path to the working directory (used for config and pidfile). Defaults to the users home directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/bepasty"
```

**Declared in:** [nixos/modules/services/misc/bepasty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bepasty.nix)
