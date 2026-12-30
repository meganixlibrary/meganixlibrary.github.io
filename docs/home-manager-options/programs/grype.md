---
title: "programs.grype"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/grype.html"
license: "MIT"
options: 3
---

# programs.grype

## `programs.grype.enable`

Whether to enable Grype.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/grype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/grype.nix)

## `programs.grype.package`

The grype package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.grype
```

**Declared in:** [home-manager/modules/programs/grype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/grype.nix)

## `programs.grype.settings`

Configuration written to `$XDG_CONFIG_HOME/grype/config.yaml`. See <https://oss.anchore.com/docs/reference/grype/configuration/> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  check-for-app-update = false;
}
```

**Declared in:** [home-manager/modules/programs/grype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/grype.nix)
