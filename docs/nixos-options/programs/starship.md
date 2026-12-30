---
title: "programs.starship"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.starship"
license: "MIT"
options: 13
---

# programs.starship

## `programs.starship.enable`

Whether to enable the Starship shell prompt.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.enableXonshIntegration`

Whether to enable Xonsh integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.enableZshIntegration`

Whether to enable zsh integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.package`

The starship package to use.

**Type:** `package`

**Default:**

```nix
pkgs.starship
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.interactiveOnly`

Whether to enable starship only when the shell is interactive. Some plugins require this to be set to false to function correctly .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.presets`

Presets files to be merged with settings in order.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "nerd-font-symbols"
]
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.settings`

Configuration included in `starship.toml`.

See <https://starship.rs/config/#prompt> for documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.transientPrompt.enable`

Whether to enable Starship's [transient prompt](https://starship.rs/advanced-config/#transientprompt-and-transientrightprompt-in-fish) feature in `fish` shells. After a command has been entered, Starship replaces the usual prompt with the terminal output of the commands defined in the `programs.starship.transientPrompt.left` and `programs.starship.transientPrompt.right` options.

This option only works with `fish`, as `bash` requires a [custom configuration](https://starship.rs/advanced-config/#transientprompt-and-transientrightprompt-in-bash) involving [Ble.sh](https://github.com/akinomyoga/ble.sh), which can be enabled with `programs.bash.blesh.enable`, but not configured using NixOS .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.transientPrompt.left`

Fish code composing the body of the `starship_transient_prompt_func` function. The output of this code will become the left side of the transient prompt.

Not setting this option (or setting it to `null`) will prevent the `starship_transient_prompt_func` function from being generated. By default, the left prompt is a bold-green '❯' character.

**Type:** `null or Fish shell code concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
"starship module character"
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)

## `programs.starship.transientPrompt.right`

Fish code composing the body of the `starship_transient_rprompt_func` function. The output of this code will become the right side of the transient prompt.

Not setting this option (or setting it to `null`) will prevent the `starship_transient_rprompt_func` function from being generated. By default, the right prompt is empty.

**Type:** `null or Fish shell code concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
"starship module time"
```

**Declared in:** [nixos/modules/programs/starship.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/starship.nix)
