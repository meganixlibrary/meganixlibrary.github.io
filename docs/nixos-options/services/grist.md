---
title: "services.grist"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.grist"
license: "MIT"
options: 17
---

# services.grist

## `services.grist.enable`

Whether to enable Grist.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.enableEnterprise`

Whether to enable Grist enterprise code.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.enableRedis`

Whether to enable Grist redis data store.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.package`

The grist-core package to use.

**Type:** `package`

**Default:**

```nix
pkgs.grist-core
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment`

Environment variables used for Grist.

See <https://github.com/gristlabs/grist-core/#environment-variables> for available environment variables.

**Type:** `open submodule of attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GRIST_DEFAULT_EMAIL = "example@example.com";
}
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.GRIST_BOOT_KEY`

Grist password for first time configuration of your instance. You must remove it when your instance is configured.

If null, this will be unset.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.GRIST_DATA_DIR`

Directory in which to store documents.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/grist-core/docs"
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.GRIST_DEFAULT_EMAIL`

The user who logs in with the email defined by GRIST_DEFAULT_EMAIL is the administrator of this Grist installation. When Grist runs for the first time, it will create an account set to the value of GRIST_DEFAULT_EMAIL.

If null, this will be unset.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.GRIST_HOST`

Address to listen on

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.GRIST_INST_DIR`

Path to Grist instance configuration files, for Grist server.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/grist-core"
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.GRIST_SANDBOX_FLAVOR`

Sandbox to use for grist documents. Only "gvisor" is supported.

**Type:** `null or string`

**Default:**

```nix
"gvisor"
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.GRIST_USER_ROOT`

An extra path to look for plugins in - Grist will scan for plugins in \$GRIST_USER_ROOT/plugins.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/grist-core"
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.GVISOR_AVAILABLE`

Whether gvisor is available for Grist.

**Type:** `string` (read only)

**Default:**

```nix
"1"
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.GVISOR_FLAGS`

The flags that are passed on to gVisor when creating a sandbox.

**Type:** `list of string`

**Default:**

```nix
[
  "-rootless"
]
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.TYPEORM_DATABASE`

Database filename for sqlite or database name for other db types.

**Type:** `string`

**Default:**

```nix
"/var/lib/grist-core/db.sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environment.TYPEORM_TYPE`

Which database type to use for storage.

**Type:** `one of "sqlite", "postgres"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)

## `services.grist.environmentFiles`

Environment files for secrets.

You must at least set GRIST_SESSION_KEY there.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/grist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grist.nix)
