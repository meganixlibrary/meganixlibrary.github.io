---
title: "services.languagetool"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.languagetool"
license: "MIT"
options: 8
---

# services.languagetool

## `services.languagetool.enable`

Whether to enable the LanguageTool server, a multilingual spelling, style, and grammar checker that helps correct or paraphrase texts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/languagetool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/languagetool.nix)

## `services.languagetool.package`

The languagetool package to use.

**Type:** `package`

**Default:**

```nix
pkgs.languagetool
```

**Declared in:** [nixos/modules/services/misc/languagetool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/languagetool.nix)

## `services.languagetool.allowOrigin`

Set the Access-Control-Allow-Origin header in the HTTP response, used for direct (non-proxy) JavaScript-based access from browsers. `"*"` to allow access from all sites.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://my-website.org"
```

**Declared in:** [nixos/modules/services/misc/languagetool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/languagetool.nix)

## `services.languagetool.jvmOptions`

Extra command line options for the JVM running languagetool. More information can be found here: <https://docs.oracle.com/en/java/javase/19/docs/specs/man/java.html#standard-options-for-java>

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-Xmx512m"
]
```

**Declared in:** [nixos/modules/services/misc/languagetool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/languagetool.nix)

## `services.languagetool.port`

Port on which LanguageTool listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8081
```

**Example:**

```nix
8081
```

**Declared in:** [nixos/modules/services/misc/languagetool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/languagetool.nix)

## `services.languagetool.public`

Whether to enable access from anywhere (rather than just localhost).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/languagetool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/languagetool.nix)

## `services.languagetool.settings`

Configuration file options for LanguageTool, see 'languagetool-http-server --help' for supported settings.

**Type:** `open submodule of attribute set of (string, package, bool, int or float)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/languagetool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/languagetool.nix)

## `services.languagetool.settings.cacheSize`

Number of sentences cached.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/misc/languagetool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/languagetool.nix)
