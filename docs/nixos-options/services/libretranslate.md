---
title: "services.libretranslate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.libretranslate"
license: "MIT"
options: 14
---

# services.libretranslate

## `services.libretranslate.enable`

Whether to enable LibreTranslate service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.enableApiKeys`

Whether to enable the API keys database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.package`

The libretranslate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libretranslate
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.configureNginx`

Configure nginx as a reverse proxy for LibreTranslate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.dataDir`

The data directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/libretranslate"
```

**Example:**

```nix
"/srv/data/libretranslate"
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.disableWebUI`

Whether to disable the Web UI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.domain`

The domain serving your LibreTranslate instance. Required for configure nginx as a reverse proxy.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"libretranslate.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.extraArgs`

Extra arguments passed to the LibreTranslate.

**Type:** `attribute set of (null or boolean or string or signed integer or list of (boolean or string or signed integer))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  debug = true;
  disable-files-translation = true;
  url-prefix = "translate";
}
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.group`

Group account under which libretranslate runs.

**Type:** `string`

**Default:**

```nix
"libretranslate"
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.host`

The address the application should listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.port`

The the application should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.threads`

Set number of threads.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Example:**

```nix
8
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.updateModels`

Update language models at startup

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)

## `services.libretranslate.user`

User account under which libretranslate runs.

**Type:** `string`

**Default:**

```nix
"libretranslate"
```

**Declared in:** [nixos/modules/services/web-apps/libretranslate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/libretranslate.nix)
