---
title: "services.iocaine"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.iocaine"
license: "MIT"
options: 6
---

# services.iocaine

## `services.iocaine.enable`

Whether to enable iocaine, the deadliest poison known to AI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/iocaine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iocaine.nix)

## `services.iocaine.package`

The iocaine package to use.

**Type:** `package`

**Default:**

```nix
pkgs.iocaine
```

**Declared in:** [nixos/modules/services/networking/iocaine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iocaine.nix)

## `services.iocaine.environment`

Environment variables for iocaine.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RUST_LOG = "info";
  RUST_BACKTRACE = "1";
}
```

**Declared in:** [nixos/modules/services/networking/iocaine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iocaine.nix)

## `services.iocaine.extraSettingsPaths`

Configuration paths to run iocaine with. Useful for secrets

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/etc/iocaine/iocaine.json"
  ./iocaine.json
]
```

**Declared in:** [nixos/modules/services/networking/iocaine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iocaine.nix)

## `services.iocaine.settings`

The configuration for iocaine. See [the configuration reference](https://iocaine.madhouse-project.org/documentation/3/configuration/) for full documentation on the fields.

**Type:** `null or (open submodule of (JSON value))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  server.default = {
    bind = "localhost:2137";
    mode = "http";
    use.handler-from = "default";
  };

  handler.default = {
    settings = {
      "ai-robots-txt-path" = "/etc/iocaine/data/ai.robots.txt-robots.json";
      sources = {
        training-corpus = [
          "/data/corpus/1984.txt"
          "/data/corpus/brave-new-world.txt"
        ];
        wordlists = [ "/data/corpus/words.txt" ];
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/iocaine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iocaine.nix)

## `services.iocaine.settings.firewall.enable`

Enables the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/iocaine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iocaine.nix)
