---
title: "services.gollum"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gollum"
license: "MIT"
options: 15
---

# services.gollum

## `services.gollum.enable`

Whether to enable Gollum, a git-powered wiki service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.package`

The gollum package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gollum
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.address`

IP address on which the web server will listen.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.allowUploads`

Enable uploads of external files

**Type:** `null or one of "dir", "page"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.branch`

Git branch to serve

**Type:** `string`

**Default:**

```nix
"master"
```

**Example:**

```nix
"develop"
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.emoji`

Parse and interpret emoji tags

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.extraConfig`

Content of the configuration file

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  wiki_options = {
    show_local_time: true
  }
  
  Precious::App.set(:wiki_options, wiki_options)
''
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.group`

Specifies the owner group of the wiki directory

**Type:** `string`

**Default:**

```nix
"gollum"
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.h1-title`

Use the first h1 as page title

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.math`

Enable support for math rendering using KaTeX

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.no-edit`

Disable editing pages

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.port`

Port on which the web server will run.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4567
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.stateDir`

Specifies the path of the repository directory. If it does not exist, Gollum will create it on startup.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/gollum"
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.user`

Specifies the owner of the wiki directory

**Type:** `string`

**Default:**

```nix
"gollum"
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)

## `services.gollum.user-icons`

Enable specific user icons for history view

**Type:** `null or one of "gravatar", "identicon"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gollum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gollum.nix)
