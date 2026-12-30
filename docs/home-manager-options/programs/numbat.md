---
title: "programs.numbat"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/numbat.html"
license: "MIT"
options: 4
---

# programs.numbat

## `programs.numbat.enable`

Whether to enable Numbat.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/numbat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/numbat.nix)

## `programs.numbat.package`

The numbat package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.numbat
```

**Declared in:** [home-manager/modules/programs/numbat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/numbat.nix)

## `programs.numbat.initFile`

User initialization file (`init.nbt`) contents. May be specified inline or as a path to a source file.

**Type:** `null or strings concatenated with "\n" or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
''
  unit kohm: ElectricResistance = kV/A
''
```

**Declared in:** [home-manager/modules/programs/numbat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/numbat.nix)

## `programs.numbat.settings`

Options to add to `config.toml`. See <https://numbat.dev/docs/cli/customization/> for options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  exchange-rates = {
    fetching-policy = "on-first-use";
  };
  intro-banner = "short";
  prompt = "> ";
}
```

**Declared in:** [home-manager/modules/programs/numbat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/numbat.nix)
