---
title: "programs.nushell"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nushell"
license: "MIT"
options: 5
---

# programs.nushell

## `programs.nushell.enable`

Whether to enable nushell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nushell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nushell.nix)

## `programs.nushell.package`

The nushell package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nushell
```

**Declared in:** [nixos/modules/programs/nushell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nushell.nix)

## `programs.nushell.autoloads`

Vendor autoload scripts to install. The default location is `share/nushell/vendor/autoload/<name>.nu`.

By default, when `programs.nushell.plugins` is non-empty, a script that registers the listed plugins via `plugin add` is generated here.

Set this to override the generated script(s).

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/nushell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nushell.nix)

## `programs.nushell.interactiveShellInit`

Shell script code called during interactive nushell initialisation.

It is installed as a vendor autoload script, so it runs after the user's `config.nu` and before their own autoload directories.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/nushell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nushell.nix)

## `programs.nushell.plugins`

List of nushell plugins to install to `lib/nushell/plugins/`.

Plugins are registered via nushell's vendor autoload on the first interactive launch of each user. After registration, plugins persist in the user's `plugin.msgpackz` and can be managed at runtime with `plugin rm` and `plugin add`.

See https://www.nushell.sh/book/plugins.html.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.nushellPlugins.formats ]
```

**Declared in:** [nixos/modules/programs/nushell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nushell.nix)
