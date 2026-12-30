---
title: "services.ollaya"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ollaya"
license: "MIT"
options: 11
---

# services.ollaya

## `services.ollaya.enable`

Whether to enable ollaya server for local decision models.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.package`

The ollaya package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ollaya
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.group`

Group under which to run ollaya. Only used when `services.ollaya.user` is set.

**Type:** `null or string`

**Default:**

```nix
config.services.ollaya.user
```

**Example:**

```nix
"ollaya"
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.home`

The home directory that the ollaya service is started in.

**Type:** `string`

**Default:**

```nix
"/var/lib/ollaya"
```

**Example:**

```nix
"/home/foo"
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.host`

IP address on which the server listens.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.loadModels`

Models to download after the ollaya service starts. This creates a separate `ollaya-model-loader.service`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "winnow:e4b"
]
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.modelsDir`

Directory where ollaya reads and stores downloaded models.

**Type:** `string`

**Default:**

```nix
${config.services.ollaya.home}/models
```

**Example:**

```nix
"/path/to/ollaya/models"
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.openFirewall`

Whether to open the firewall for ollaya. This adds `services.ollaya.port` to `networking.firewall.allowedTCPPorts`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.port`

Port on which the server listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
11435
```

**Example:**

```nix
11111
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.settings`

Environment variables passed to the ollaya server process. See <https://ollaya.dev/docs/cli#ollaya-serve> for available variables.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  OLLAYA_DEVICE = "cuda";
  OLLAYA_KEEP_ALIVE = "30m";
}
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)

## `services.ollaya.user`

User account under which to run ollaya. Defaults to [`DynamicUser`](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#DynamicUser=) when set to `null`.

The user will automatically be created when this option is non-null.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"ollaya"
```

**Declared in:** [nixos/modules/services/misc/ollaya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ollaya.nix)
