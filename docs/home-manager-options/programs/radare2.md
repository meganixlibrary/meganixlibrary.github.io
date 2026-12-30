---
title: "programs.radare2"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/radare2.html"
license: "MIT"
options: 5
---

# programs.radare2

## `programs.radare2.enable`

Whether to enable radare2.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/radare2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radare2.nix)

## `programs.radare2.package`

The radare2 package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.radare2
```

**Declared in:** [home-manager/modules/programs/radare2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radare2.nix)

## `programs.radare2.extraConfig`

Extra commands appended to the radare2 startup script after [`programs.radare2.settings`](#programsradare2settings).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  eco bobcrawl
''
```

**Declared in:** [home-manager/modules/programs/radare2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radare2.nix)

## `programs.radare2.plugins`

radare2 plugin packages. Each package must provide its plugins in `lib/radare2/plugins`. They are linked into radare2's user plugin directory, `$XDG_DATA_HOME/radare2/plugins`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/radare2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radare2.nix)

## `programs.radare2.settings`

Evaluation variables written to the radare2 startup script as raw `'e key=value` commands, so special characters in values are not interpreted as commands. Boolean values are written as `true` or `false`.

See <https://book.rada.re/first_steps/configuration.html> for more information, and use [`programs.radare2.extraConfig`](#programsradare2extraconfig) to add arbitrary commands.

**Type:** `attribute set of (boolean or signed integer or floating point number or (optionally newline-terminated) single-line string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "asm.describe" = true;
  "scr.color" = 2;
  "scr.utf8" = true;
}
```

**Declared in:** [home-manager/modules/programs/radare2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radare2.nix)
