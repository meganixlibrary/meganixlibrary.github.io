---
title: "programs.boxxy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/boxxy.html"
license: "MIT"
options: 10
---

# programs.boxxy

## `programs.boxxy.enable`

Whether to enable boxxy: Boxes in badly behaving applications.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)

## `programs.boxxy.package`

The boxxy package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.boxxy
```

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)

## `programs.boxxy.rules`

List of boxxy rules

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)

## `programs.boxxy.rules.*.context`

Apply redirection ONLY when in a certain directory.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/home/example/Projects/my-project"
]
```

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)

## `programs.boxxy.rules.*.env`

Give certain environment variables for said match.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MY_ENV_VAR = "my_env_var_value";
}
```

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)

## `programs.boxxy.rules.*.mode`

Does the current path redirect a file or a directory?

**Type:** `one of "file", "directory"`

**Default:**

```nix
"directory"
```

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)

## `programs.boxxy.rules.*.name`

Unique identifier of the boxxy rule. This can be any single-line string.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)

## `programs.boxxy.rules.*.only`

Apply redirection ONLY to specified executable names.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "bash"
  "/usr/bin/sh"
]
```

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)

## `programs.boxxy.rules.*.rewrite`

Where that file/directory should be rewritten to.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"${config.xdg.configHome}/ssh"
```

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)

## `programs.boxxy.rules.*.target`

What directory/file to redirect.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"~/.ssh"
```

**Declared in:** [home-manager/modules/programs/boxxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/boxxy.nix)
