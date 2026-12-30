---
title: "programs.carapace"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/carapace.html"
license: "MIT"
options: 8
---

# programs.carapace

## `programs.carapace.enable`

Whether to enable carapace, a multi-shell multi-command argument completer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/carapace.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/carapace.nix)

## `programs.carapace.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/carapace.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/carapace.nix)

## `programs.carapace.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/carapace.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/carapace.nix)

## `programs.carapace.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/carapace.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/carapace.nix)

## `programs.carapace.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/carapace.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/carapace.nix)

## `programs.carapace.package`

The carapace package to use.

**Type:** `package`

**Default:**

```nix
pkgs.carapace
```

**Declared in:** [home-manager/modules/programs/carapace.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/carapace.nix)

## `programs.carapace.environment`

Environment variables for Carapace. Boolean values are converted to `1` or `0` when the package is wrapped.

See <https://carapace-sh.github.io/carapace-bin/setup/environment.html> for the available environment variables.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CARAPACE_BRIDGES = "zsh,fish,bash";
  CARAPACE_MATCH = true;
}
```

**Declared in:** [home-manager/modules/programs/carapace.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/carapace.nix)

## `programs.carapace.extraPackages`

Extra packages available to Carapace. This can be used to make completers listed in `programs.carapace.environment.CARAPACE_BRIDGES` available.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [
  inshellisense
  fish
]
```

**Declared in:** [home-manager/modules/programs/carapace.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/carapace.nix)
