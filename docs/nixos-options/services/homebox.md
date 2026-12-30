---
title: "services.homebox"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.homebox"
license: "MIT"
options: 8
---

# services.homebox

## `services.homebox.enable`

Whether to enable homebox.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/homebox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/homebox.nix)

## `services.homebox.package`

The homebox package to use.

**Type:** `package`

**Default:**

```nix
pkgs.homebox
```

**Declared in:** [nixos/modules/services/web-apps/homebox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/homebox.nix)

## `services.homebox.database.createLocally`

Configure local PostgreSQL database server for Homebox.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/homebox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/homebox.nix)

## `services.homebox.group`

Group under which Homebox runs.

**Type:** `string`

**Default:**

```nix
"homebox"
```

**Declared in:** [nixos/modules/services/web-apps/homebox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/homebox.nix)

## `services.homebox.secrets`

This follows the same structure as [`services.homebox.settings`](#serviceshomeboxsettings) but the value of each key is a path.

The specified secret path is then read by systemd via [`LoadCredential=`](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#Credentials) and templated into [`services.homebox.settings`](#serviceshomeboxsettings) for you.

**Type:** `open submodule of attribute set of absolute path not in the Nix store`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  HBOX_AUTH_API_KEY_PEPPER = "/run/secrets/homebox-api-pepper";
}
```

**Declared in:** [nixos/modules/services/web-apps/homebox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/homebox.nix)

## `services.homebox.secrets.HBOX_AUTH_API_KEY_PEPPER`

Path to the API key pepper secret file (required for homebox to start).

**Type:** `absolute path not in the Nix store`

**Default:**

```nix
"/var/lib/homebox/api-pepper-secret"
```

**Example:**

```nix
"/run/secrets/homebox-api-pepper"
```

**Declared in:** [nixos/modules/services/web-apps/homebox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/homebox.nix)

## `services.homebox.settings`

The homebox configuration as environment variables. For definitions and available options see the upstream [documentation](https://homebox.software/en/configure/#configure-homebox).

**Type:** `open submodule of attribute set of (null or string)`

**Default:**

```nix
{
  HBOX_STORAGE_CONN_STRING = "file:///var/lib/homebox?no_tmp_dir=1";
  HBOX_STORAGE_PREFIX_PATH = "data";
  HBOX_DATABASE_DRIVER = "sqlite3";
  HBOX_DATABASE_SQLITE_PATH = "/var/lib/homebox/data/homebox.db?_pragma=busy_timeout=999&_pragma=journal_mode=WAL&_fk=1";
  HBOX_OPTIONS_ALLOW_REGISTRATION = "false";
  HBOX_OPTIONS_GITHUB_RELEASE_CHECK = "false";
  HBOX_MODE = "production";
  HOME = "/var/lib/homebox";
}
```

**Declared in:** [nixos/modules/services/web-apps/homebox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/homebox.nix)

## `services.homebox.user`

User account under which Homebox runs.

**Type:** `string`

**Default:**

```nix
"homebox"
```

**Declared in:** [nixos/modules/services/web-apps/homebox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/homebox.nix)
