---
title: "programs.kraftkit"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/kraftkit.html"
license: "MIT"
options: 3
---

# programs.kraftkit

## `programs.kraftkit.enable`

Whether to enable kraftkit - CLI to build and use customized unikernel VMs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kraftkit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kraftkit.nix)

## `programs.kraftkit.package`

The kraft package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.kraft
```

**Declared in:** [home-manager/modules/programs/kraftkit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kraftkit.nix)

## `programs.kraftkit.settings`

Configuration written to `$XDG_CONFIG_HOME/kraftkit/config.yaml`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
no_prompt = true;
log = {
  level = "info";
  type = "fancy";
};
```

**Declared in:** [home-manager/modules/programs/kraftkit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kraftkit.nix)
