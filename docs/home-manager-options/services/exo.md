---
title: "services.exo"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/exo.html"
license: "MIT"
options: 4
---

# services.exo

## `services.exo.enable`

Whether to enable exo local AI cluster node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/exo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/exo.nix)

## `services.exo.package`

The exo package to use.

**Type:** `package`

**Default:**

```nix
pkgs.exo
```

**Declared in:** [home-manager/modules/services/exo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/exo.nix)

## `services.exo.environmentVariables`

Environment variables for the exo service.

See <https://github.com/exo-explore/exo#environment-variables> for supported environment variables.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  EXO_LIBP2P_NAMESPACE = "home-cluster";
  EXO_OFFLINE = "true";
}
```

**Declared in:** [home-manager/modules/services/exo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/exo.nix)

## `services.exo.extraArgs`

Extra command-line arguments passed to `exo`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-worker"
]
```

**Declared in:** [home-manager/modules/services/exo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/exo.nix)
