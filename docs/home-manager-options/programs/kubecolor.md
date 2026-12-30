---
title: "programs.kubecolor"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/kubecolor.html"
license: "MIT"
options: 5
---

# programs.kubecolor

## `programs.kubecolor.enable`

Whether to enable kubecolor - Colorize your kubectl output.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kubecolor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubecolor.nix)

## `programs.kubecolor.enableAlias`

When set to true, it will create an alias for kubectl pointing to kubecolor, thus making kubecolor the default kubectl client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kubecolor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubecolor.nix)

## `programs.kubecolor.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kubecolor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubecolor.nix)

## `programs.kubecolor.package`

The kubecolor package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kubecolor
```

**Declared in:** [home-manager/modules/programs/kubecolor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubecolor.nix)

## `programs.kubecolor.settings`

Configuration written to `~/.kube/color.yaml` (Linux) or `Library/Application Support/kube/color.yaml` (Darwin). See <https://kubecolor.github.io/reference/config/> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
kubectl = lib.getExe pkgs.kubectl
preset = "dark";
paging = "auto";
```

**Declared in:** [home-manager/modules/programs/kubecolor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubecolor.nix)
