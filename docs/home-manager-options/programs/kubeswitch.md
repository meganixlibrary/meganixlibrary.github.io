---
title: "programs.kubeswitch"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/kubeswitch.html"
license: "MIT"
options: 7
---

# programs.kubeswitch

## `programs.kubeswitch.enable`

Whether to enable the kubectx for operators.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kubeswitch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubeswitch.nix)

## `programs.kubeswitch.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kubeswitch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubeswitch.nix)

## `programs.kubeswitch.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kubeswitch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubeswitch.nix)

## `programs.kubeswitch.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kubeswitch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubeswitch.nix)

## `programs.kubeswitch.package`

The kubeswitch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kubeswitch
```

**Declared in:** [home-manager/modules/programs/kubeswitch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubeswitch.nix)

## `programs.kubeswitch.commandName`

The name of the command to use

**Type:** `string`

**Default:**

```nix
"kswitch"
```

**Declared in:** [home-manager/modules/programs/kubeswitch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubeswitch.nix)

## `programs.kubeswitch.settings`

Configuration written to `~/.kube/switch-config.yaml`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  kind = "SwitchConfig";
  kubeconfigName = "*.myconfig";
  kubeconfigStores = [
    {
      kind = "filesystem";
      kubeconfigName = "*.myconfig";
      paths = [
        "~/.kube/my-other-kubeconfigs/"
      ];
    }
  ];
  version = "v1alpha1";
}
```

**Declared in:** [home-manager/modules/programs/kubeswitch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kubeswitch.nix)
