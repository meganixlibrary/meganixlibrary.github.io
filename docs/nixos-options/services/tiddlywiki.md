---
title: "services.tiddlywiki"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tiddlywiki"
license: "MIT"
options: 2
---

# services.tiddlywiki

## `services.tiddlywiki.enable`

Whether to enable TiddlyWiki nodejs server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tiddlywiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tiddlywiki.nix)

## `services.tiddlywiki.listenOptions`

Parameters passed to `--listen` command. Refer to <https://tiddlywiki.com/#WebServer> for details on supported values.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  credentials = "../credentials.csv";
  port = 3456;
  readers = "(authenticated)";
}
```

**Declared in:** [nixos/modules/services/misc/tiddlywiki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tiddlywiki.nix)
