---
title: "programs.bash"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.bash"
license: "MIT"
options: 16
---

# programs.bash

## `programs.bash.enable`

Whenever to configure Bash as an interactive shell. Note that this tries to make Bash the default [`users.defaultUserShell`](../users.md#usersdefaultusershell), which in turn means that you might need to explicitly set this variable if you have another shell configured with NixOS.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/bash/bash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/bash.nix)

## `programs.bash.enableLsColors`

Whether to enable extra colors in directory listings.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/bash/ls-colors.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/ls-colors.nix)

## `programs.bash.blesh.enable`

Whether to enable blesh, a full-featured line editor written in pure Bash.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/bash/blesh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/blesh.nix)

## `programs.bash.completion.enable`

Whether to enable Bash completion for all interactive bash shells.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/bash/bash-completion.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/bash-completion.nix)

## `programs.bash.completion.package`

The bash-completion package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bash-completion
```

**Declared in:** [nixos/modules/programs/bash/bash-completion.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/bash-completion.nix)

## `programs.bash.interactiveShellInit`

Shell script code called during interactive bash shell initialisation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/bash/bash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/bash.nix)

## `programs.bash.loginShellInit`

Shell script code called during login bash shell initialisation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/bash/bash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/bash.nix)

## `programs.bash.logout`

Shell script code called during login bash shell logout.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  printf '\e]0;\a'
''
```

**Declared in:** [nixos/modules/programs/bash/bash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/bash.nix)

## `programs.bash.lsColorsFile`

Alternative colorscheme for ls colors

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
${pkgs.dircolors-solarized}/ansi-dark
```

**Declared in:** [nixos/modules/programs/bash/ls-colors.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/ls-colors.nix)

## `programs.bash.promptInit`

Shell script code used to initialise the bash prompt.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  # Provide a nice prompt if the terminal supports it.
  if [ "$TERM" != "dumb" ] || [ -n "$INSIDE_EMACS" ]; then
    PROMPT_COLOR="1;31m"
    ((UID)) && PROMPT_COLOR="1;32m"
    if [ -n "$INSIDE_EMACS" ]; then
      # Emacs term mode doesn't support xterm title escape sequence (\e]0;)
      PS1="\n\[\033[$PROMPT_COLOR\][\u@\h:\w]\\$\[\033[0m\] "
    else
      PS1="\n\[\033[$PROMPT_COLOR\][\[\e]0;\u@\h: \w\a\]\u@\h:\w]\\$\[\033[0m\] "
    fi
    if test "$TERM" = "xterm"; then
      PS1="\[\033]2;\h:\u:\w\007\]$PS1"
    fi
  fi
''
```

**Declared in:** [nixos/modules/programs/bash/bash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/bash.nix)

## `programs.bash.shellAliases`

Set of aliases for bash shell, which overrides [`environment.shellAliases`](../environment.md#environmentshellaliases). See [`environment.shellAliases`](../environment.md#environmentshellaliases) for an option format description.

**Type:** `attribute set of (null or string or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/bash/bash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/bash.nix)

## `programs.bash.shellInit`

Shell script code called during bash shell initialisation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/bash/bash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/bash.nix)

## `programs.bash.undistractMe.enable`

Whether to enable notifications when long-running terminal commands complete.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/bash/undistract-me.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/undistract-me.nix)

## `programs.bash.undistractMe.playSound`

Whether to enable notification sounds when long-running terminal commands complete.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/bash/undistract-me.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/undistract-me.nix)

## `programs.bash.undistractMe.timeout`

Number of seconds it would take for a command to be considered long-running.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/programs/bash/undistract-me.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bash/undistract-me.nix)

## `programs.bash.vteIntegration`

Whether to enable Bash integration for VTE terminals. This allows it to preserve the current directory of the shell across terminals.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/config/vte.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/vte.nix)
