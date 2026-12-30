---
title: "services.artalk"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.artalk"
license: "MIT"
options: 10
---

# services.artalk

## `services.artalk.enable`

Whether to enable artalk, a comment system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)

## `services.artalk.package`

The artalk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.artalk
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)

## `services.artalk.allowModify`

allow Artalk store the settings to config file persistently

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)

## `services.artalk.configFile`

Artalk config file path. If it is not exist, Artalk will generate one.

**Type:** `string`

**Default:**

```nix
"/etc/artalk/config.yml"
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)

## `services.artalk.group`

Artalk group name.

**Type:** `string`

**Default:**

```nix
"artalk"
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)

## `services.artalk.settings`

The artalk configuration.

If you set allowModify to true, Artalk will be able to store the settings in the config file persistently. This section's content will update in the config file after the service restarts.

Options containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)

## `services.artalk.settings.host`

Artalk server listen host

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)

## `services.artalk.settings.port`

Artalk server listen port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
23366
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)

## `services.artalk.user`

Artalk user name.

**Type:** `string`

**Default:**

```nix
"artalk"
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)

## `services.artalk.workdir`

Artalk working directory

**Type:** `string`

**Default:**

```nix
"/var/lib/artalk"
```

**Declared in:** [nixos/modules/services/web-apps/artalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/artalk.nix)
