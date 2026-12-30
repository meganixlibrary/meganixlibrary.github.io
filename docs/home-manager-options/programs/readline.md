---
title: "programs.readline"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/readline.html"
license: "MIT"
options: 5
---

# programs.readline

## `programs.readline.enable`

Whether to enable readline.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/readline.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/readline.nix)

## `programs.readline.bindings`

Readline bindings.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "\\C-h" = "backward-kill-word";
}
```

**Declared in:** [home-manager/modules/programs/readline.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/readline.nix)

## `programs.readline.extraConfig`

Configuration lines appended unchanged to the end of the `~/.inputrc` file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/readline.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/readline.nix)

## `programs.readline.includeSystemConfig`

Whether to include the system-wide configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/readline.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/readline.nix)

## `programs.readline.variables`

Readline customization variable assignments.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  expand-tilde = true;
}
```

**Declared in:** [home-manager/modules/programs/readline.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/readline.nix)
