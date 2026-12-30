---
title: "programs.riff"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/riff.html"
license: "MIT"
options: 4
---

# programs.riff

## `programs.riff.enable`

Enable the \<command>riff\</command> diff highlighter. See \<link xlink:href="https://github.com/walles/riff" />.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/riff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/riff.nix)

## `programs.riff.enableGitIntegration`

Whether to enable git integration for riff.

When enabled, riff will be configured as git's pager for diff, log, and show commands.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/riff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/riff.nix)

## `programs.riff.package`

The riffdiff package to use.

**Type:** `package`

**Default:**

```nix
pkgs.riffdiff
```

**Declared in:** [home-manager/modules/programs/riff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/riff.nix)

## `programs.riff.commandLineOptions`

Command line arguments to include in the \<command>RIFF\</command> environment variable.

Run \<command>riff --help\</command> for a full list of options

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-adds-only-special"
]
```

**Declared in:** [home-manager/modules/programs/riff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/riff.nix)
