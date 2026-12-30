---
title: "programs.bash"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/bash.html"
license: "MIT"
options: 16
---

# programs.bash

## `programs.bash.enable`

Whether to enable GNU Bourne-Again SHell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.enableCompletion`

Whether to enable Bash completion for all interactive Bash shells.

Note, if you use NixOS or nix-darwin and do not have Bash completion enabled in the system configuration, then make sure to add

```nix
  environment.pathsToLink = [ "/share/bash-completion" ];
```

to your system configuration to get completion for system packages. Note, the legacy `/etc/bash_completion.d` path is not supported by Home Manager.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.enableVteIntegration`

Whether to enable integration with terminals using the VTE library. This will let the terminal track the current working directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/vte.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/vte.nix)

## `programs.bash.package`

The bash package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.bashInteractive
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.bashrcExtra`

Extra commands that should be placed in `~/.bashrc`. Note that these commands will be run even in non-interactive shells.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.historyControl`

Controlling how commands are saved on the history list.

**Type:** `list of (one of "erasedups", "ignoredups", "ignorespace", "ignoreboth")`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.historyFile`

Location of the bash history file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.historyFileSize`

Number of history lines to keep on file.

**Type:** `null or signed integer`

**Default:**

```nix
100000
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.historyIgnore`

List of commands that should not be saved to the history list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "ls"
  "cd"
  "exit"
]
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.historySize`

Number of history lines to keep in memory.

**Type:** `null or signed integer`

**Default:**

```nix
10000
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.initExtra`

Extra commands that should be run when initializing an interactive shell.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.logoutExtra`

Extra commands that should be run when logging out of an interactive shell.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.profileExtra`

Extra commands that should be run when initializing a login shell.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.sessionVariables`

Environment variables that will be set for the Bash session.

Setting a value to `null` will skip setting the variable at all, which may be useful when overriding.

**Type:** `lazy attribute set of (null or string or absolute path or signed integer or floating point number or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MAILCHECK = 30;
}
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.shellAliases`

An attribute set that maps aliases (the top level attribute names in this option) to command strings or directly to build outputs.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ".." = "cd ..";
  ll = "ls -l";
}
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)

## `programs.bash.shellOptions`

Shell options to set. Prefix an option with "`-`" to unset.

**Type:** `list of string`

**Default:**

```nix
[
  "histappend"
  "extglob"
  "globstar"
  "checkjobs"
]
```

**Example:**

```nix
[
  "extglob"
  "-cdspell"
]
```

**Declared in:** [home-manager/modules/programs/bash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bash.nix)
