---
title: "services.renovate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.renovate"
license: "MIT"
options: 8
---

# services.renovate

## `services.renovate.enable`

Whether to enable renovate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/renovate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/renovate.nix)

## `services.renovate.package`

The renovate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.renovate
```

**Declared in:** [nixos/modules/services/misc/renovate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/renovate.nix)

## `services.renovate.credentials`

Allows configuring environment variable credentials for renovate, read from files. This should always be used for passing confidential data to renovate.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RENOVATE_TOKEN = "/etc/renovate/token";
}
```

**Declared in:** [nixos/modules/services/misc/renovate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/renovate.nix)

## `services.renovate.environment`

Extra environment variables to export to the Renovate process from the systemd unit configuration.

See <https://docs.renovatebot.com/config-overview> for available environment variables.

**Type:** `attribute set of (null or string or absolute path or package)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LOG_LEVEL = "debug";
}
```

**Declared in:** [nixos/modules/services/misc/renovate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/renovate.nix)

## `services.renovate.runtimePackages`

Packages available to renovate.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/renovate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/renovate.nix)

## `services.renovate.schedule`

How often to run renovate. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for the format.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"*:0/10"
```

**Declared in:** [nixos/modules/services/misc/renovate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/renovate.nix)

## `services.renovate.settings`

Renovate's global configuration. If you want to pass secrets to renovate, please use [`services.renovate.credentials`](#servicesrenovatecredentials) for that.

See <https://docs.renovatebot.com/config-overview> for available settings.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  endpoint = "https://git.example.com";
  gitAuthor = "Renovate <renovate@example.com>";
  platform = "gitea";
}
```

**Declared in:** [nixos/modules/services/misc/renovate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/renovate.nix)

## `services.renovate.validateSettings`

Whether to run renovate's config validator on the built configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/renovate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/renovate.nix)
