---
title: "programs.ne"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ne.html"
license: "MIT"
options: 7
---

# programs.ne

## `programs.ne.enable`

Whether to enable ne.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ne.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ne.nix)

## `programs.ne.package`

The ne package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ne
```

**Declared in:** [home-manager/modules/programs/ne.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ne.nix)

## `programs.ne.automaticPreferences`

Automatic preferences files for ne.

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  nix = ''
    TAB 0
    TS 2
  '';
  js = ''
    TS 4
  '';
}
```

**Declared in:** [home-manager/modules/programs/ne.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ne.nix)

## `programs.ne.defaultPreferences`

Default preferences for ne.

Equivalent to `programs.ne.automaticPreferences.".default"`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/ne.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ne.nix)

## `programs.ne.keybindings`

Keybinding file for ne.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  KEY 7f BS
  SEQ "\x1b[1;5D" 7f
''
```

**Declared in:** [home-manager/modules/programs/ne.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ne.nix)

## `programs.ne.menus`

Menu configuration file for ne.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/ne.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ne.nix)

## `programs.ne.virtualExtensions`

Virtual extensions configuration file for ne.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  sh   1  ^#!\s*/.*\b(bash|sh|ksh|zsh)\s*
  csh  1  ^#!\s*/.*\b(csh|tcsh)\s*
''
```

**Declared in:** [home-manager/modules/programs/ne.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ne.nix)
