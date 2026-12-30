---
title: "services.hound"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hound"
license: "MIT"
options: 7
---

# services.hound

## `services.hound.enable`

Whether to enable hound.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/hound.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/hound.nix)

## `services.hound.package`

The hound package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hound
```

**Declared in:** [nixos/modules/services/search/hound.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/hound.nix)

## `services.hound.group`

Group the hound daemon should execute under.

**Type:** `string`

**Default:**

```nix
"hound"
```

**Declared in:** [nixos/modules/services/search/hound.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/hound.nix)

## `services.hound.home`

The path to use as hound's \$HOME. If the default user "hound" is configured then this is the home of the "hound" user.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/hound"
```

**Declared in:** [nixos/modules/services/search/hound.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/hound.nix)

## `services.hound.listen`

Listen on this \[IP\]:port

**Type:** `string`

**Default:**

```nix
"0.0.0.0:6080"
```

**Example:**

```nix
":6080"
```

**Declared in:** [nixos/modules/services/search/hound.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/hound.nix)

## `services.hound.settings`

The full configuration of the Hound daemon. See the upstream documentation <https://github.com/hound-search/hound/blob/main/docs/config-options.md> for details.

> **Note:** The `dbpath` should be an absolute path to a writable directory. :::.com/hound-search/hound/blob/main/docs/config-options.md>.

**Type:** `JSON value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  max-concurrent-indexers = 2;
  repos.nixpkgs.url = "https://www.github.com/NixOS/nixpkgs.git";
}
```

**Declared in:** [nixos/modules/services/search/hound.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/hound.nix)

## `services.hound.user`

User the hound daemon should execute under.

**Type:** `string`

**Default:**

```nix
"hound"
```

**Declared in:** [nixos/modules/services/search/hound.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/hound.nix)
