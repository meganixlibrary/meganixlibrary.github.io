---
title: "services.snips-sh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.snips-sh"
license: "MIT"
options: 7
---

# services.snips-sh

## `services.snips-sh.enable`

Whether to enable snips.sh.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/snips-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/snips-sh.nix)

## `services.snips-sh.package`

The snips-sh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.snips-sh
```

**Declared in:** [nixos/modules/services/web-apps/snips-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/snips-sh.nix)

## `services.snips-sh.environmentFile`

Additional environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Sensitive secrets such as `SNIPS_SSH_HOSTKEYPATH` and `SNIPS_METRICS_STATSD` may be passed to the service while avoiding potentially making them world-readable in the nix store or to convert an existing non-nix installation with minimum hassle.

Note that this file needs to be available on the host on which `snips-sh` is running.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/snips-sh.env"
```

**Declared in:** [nixos/modules/services/web-apps/snips-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/snips-sh.nix)

## `services.snips-sh.settings`

The configuration of snips-sh is done through environment variables, therefore you must use upper snake case (e.g. `SNIPS_HTTP_INTERNAL`).

Based on the attributes passed to this config option an environment file will be generated that is passed to snips-sh's systemd service.

The available configuration options can be found in [self-hosting guide](https://github.com/robherley/snips.sh/blob/main/docs/self-hosting.md#configuration) to find about the environment variables you can use.

**Type:** `open submodule of attribute set of (null or string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SNIPS_HTTP_INTERNAL = "http://0.0.0.0:8080";
  SNIPS_SSH_INTERNAL = "ssh://0.0.0.0:2222";
}
```

**Declared in:** [nixos/modules/services/web-apps/snips-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/snips-sh.nix)

## `services.snips-sh.settings.SNIPS_HTTP_INTERNAL`

The internal HTTP address of the service

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/snips-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/snips-sh.nix)

## `services.snips-sh.settings.SNIPS_SSH_INTERNAL`

The internal SSH address of the service

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/snips-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/snips-sh.nix)

## `services.snips-sh.stateDir`

The state directory of the service.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/snips-sh"
```

**Declared in:** [nixos/modules/services/web-apps/snips-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/snips-sh.nix)
