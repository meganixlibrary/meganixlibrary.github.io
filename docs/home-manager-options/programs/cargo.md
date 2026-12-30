---
title: "programs.cargo"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/cargo.html"
license: "MIT"
options: 4
---

# programs.cargo

## `programs.cargo.enable`

Whether to enable management of cargo config.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/cargo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cargo.nix)

## `programs.cargo.package`

The cargo package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.cargo
```

**Declared in:** [home-manager/modules/programs/cargo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cargo.nix)

## `programs.cargo.cargoHome`

Directory to store cargo configuration & state. Setting this also sets \$CARGO_HOME.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
${config.xdg.dataHome}/cargo
```

**Declared in:** [home-manager/modules/programs/cargo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cargo.nix)

## `programs.cargo.settings`

Available configuration options for the \$CARGO_HOME/config see: https://doc.rust-lang.org/cargo/reference/config.html

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/cargo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cargo.nix)
