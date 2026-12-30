---
title: "programs.less"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/less.html"
license: "MIT"
options: 4
---

# programs.less

## `programs.less.enable`

Whether to enable less, opposite of more.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/less.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/less.nix)

## `programs.less.package`

The less package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.less
```

**Declared in:** [home-manager/modules/programs/less.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/less.nix)

## `programs.less.config`

Configuration for `less`, written to `$XDG_CONFIG_HOME/lesskey`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  #command
  s        back-line
  t        forw-line
''
```

**Declared in:** [home-manager/modules/programs/less.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/less.nix)

## `programs.less.options`

Options to be set via `$LESS`.

**Type:** `(list of string) or (attribute set of (boolean or signed integer or string or list of (boolean or signed integer or string))) convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
{
  RAW-CONTROL-CHARS = true;
  quiet = true;
  wheel-lines = 3;
}
```

**Declared in:** [home-manager/modules/programs/less.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/less.nix)
