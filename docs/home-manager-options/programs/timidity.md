---
title: "programs.timidity"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/timidity.html"
license: "MIT"
options: 4
---

# programs.timidity

## `programs.timidity.enable`

Whether to enable timidity, a software MIDI renderer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/timidity.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/timidity.nix)

## `programs.timidity.package`

The timidity package to use.

**Type:** `package`

**Default:**

```nix
pkgs.timidity
```

**Declared in:** [home-manager/modules/programs/timidity.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/timidity.nix)

## `programs.timidity.extraConfig`

Extra configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  soundfont ${pkgs.soundfont-fluid}/share/soundfonts/FluidR3_GM2-2.sf2
''
```

**Declared in:** [home-manager/modules/programs/timidity.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/timidity.nix)

## `programs.timidity.finalPackage`

Resulting package.

**Type:** `package` (read only)

**Declared in:** [home-manager/modules/programs/timidity.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/timidity.nix)
