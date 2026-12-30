---
title: "programs.bun"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/bun.html"
license: "MIT"
options: 4
---

# programs.bun

## `programs.bun.enable`

Whether to enable Bun JavaScript runtime.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bun.nix)

## `programs.bun.enableGitIntegration`

Whether to enable Git integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bun.nix)

## `programs.bun.package`

The bun package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.bun
```

**Declared in:** [home-manager/modules/programs/bun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bun.nix)

## `programs.bun.settings`

Configuration written to `$XDG_CONFIG_HOME/.bunfig.toml`.

See <https://bun.sh/docs/runtime/bunfig> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  install = {
    lockfile = {
      print = "yarn";
    };
  };
  smol = true;
  telemetry = false;
  test = {
    coverage = true;
    coverageThreshold = 0.9;
  };
}
```

**Declared in:** [home-manager/modules/programs/bun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bun.nix)
