---
title: "services.soft-serve"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.soft-serve"
license: "MIT"
options: 3
---

# services.soft-serve

## `services.soft-serve.enable`

Whether to enable soft-serve.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/soft-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/soft-serve.nix)

## `services.soft-serve.package`

The soft-serve package to use.

**Type:** `package`

**Default:**

```nix
pkgs.soft-serve
```

**Declared in:** [nixos/modules/services/misc/soft-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/soft-serve.nix)

## `services.soft-serve.settings`

The contents of the configuration file for soft-serve.

See <https://charm.sh/blog/self-hosted-soft-serve/>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  name = "user's repos";
  log_format = "text";
  ssh = {
    listen_addr = ":23231";
    public_url = "ssh://localhost:23231";
    max_timeout = 30;
    idle_timeout = 120;
  };
  stats.listen_addr = ":23233";
}
```

**Declared in:** [nixos/modules/services/misc/soft-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/soft-serve.nix)
