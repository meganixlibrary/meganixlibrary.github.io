---
title: "services.radicale"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.radicale"
license: "MIT"
options: 8
---

# services.radicale

## `services.radicale.enable`

Whether to enable Radicale CalDAV and CardDAV server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/radicale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radicale.nix)

## `services.radicale.package`

Radicale package to use.

**Type:** `package`

**Default:**

```nix
pkgs.radicale
```

**Declared in:** [nixos/modules/services/networking/radicale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radicale.nix)

## `services.radicale.config`

Radicale configuration, this will set the service configuration file. This option is mutually exclusive with `settings`. This option is deprecated. Use `settings` instead.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/radicale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radicale.nix)

## `services.radicale.extraArgs`

Extra arguments passed to the Radicale daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/radicale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radicale.nix)

## `services.radicale.group`

Group under which Radicale runs.

**Type:** `string`

**Default:**

```nix
"radicale"
```

**Declared in:** [nixos/modules/services/networking/radicale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radicale.nix)

## `services.radicale.rights`

Configuration for Radicale's rights file. See <https://radicale.org/v3.html#authentication-and-rights>. This option only works in conjunction with `settings`. Setting this will also set `settings.rights.type` and `settings.rights.file` to appropriate values.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Example:**

```nix
root = {
  user = ".+";
  collection = "";
  permissions = "R";
};
principal = {
  user = ".+";
  collection = "{user}";
  permissions = "RW";
};
calendars = {
  user = ".+";
  collection = "{user}/[^/]+";
  permissions = "rw";
};
```

**Declared in:** [nixos/modules/services/networking/radicale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radicale.nix)

## `services.radicale.settings`

Configuration for Radicale. See <https://radicale.org/v3.html#configuration>. This option is mutually exclusive with `config`.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Example:**

```nix
server = {
  hosts = [ "0.0.0.0:5232" "[::]:5232" ];
};
auth = {
  type = "htpasswd";
  htpasswd_filename = "/etc/radicale/users";
  htpasswd_encryption = "bcrypt";
};
storage = {
  filesystem_folder = "/var/lib/radicale/collections";
};
```

**Declared in:** [nixos/modules/services/networking/radicale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radicale.nix)

## `services.radicale.user`

User account under which Radicale runs.

**Type:** `string`

**Default:**

```nix
"radicale"
```

**Declared in:** [nixos/modules/services/networking/radicale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radicale.nix)
