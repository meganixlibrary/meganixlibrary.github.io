---
title: "programs.rizin"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/rizin.html"
license: "MIT"
options: 4
---

# programs.rizin

## `programs.rizin.enable`

Whether to enable Rizin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rizin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rizin.nix)

## `programs.rizin.package`

The rizin package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.rizin
```

**Declared in:** [home-manager/modules/programs/rizin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rizin.nix)

## `programs.rizin.extraConfig`

Extra run configuration written to `rizinrc`. See <https://book.rizin.re/src/configuration/initial_scripts.html> for more information.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  e asm.bytes=true
  e asm.bytes.space=true
  b 0x100
''
```

**Declared in:** [home-manager/modules/programs/rizin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rizin.nix)

## `programs.rizin.settings`

Set of runtime configuration values written to the initial runcommands file. See <https://book.rizin.re/src/configuration/initial_scripts.html> for more information and use [`programs.rizin.extraConfig`](#programsrizinextraconfig) to manually add commands.

**Type:** `attribute set of (string or signed integer or boolean or floating point number)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "asm.bytes" = true;
  "asm.bytes.space" = true;
}
```

**Declared in:** [home-manager/modules/programs/rizin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rizin.nix)
