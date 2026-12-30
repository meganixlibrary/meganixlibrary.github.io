---
title: "programs.k9s"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/k9s.html"
license: "MIT"
options: 9
---

# programs.k9s

## `programs.k9s.enable`

Whether to enable k9s - Kubernetes CLI To Manage Your Clusters In Style.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/k9s.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/k9s.nix)

## `programs.k9s.package`

The k9s package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.k9s
```

**Declared in:** [home-manager/modules/programs/k9s.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/k9s.nix)

## `programs.k9s.aliases`

Aliases written to `$XDG_CONFIG_HOME/k9s/aliases.yaml` (linux) or `Library/Application Support/k9s/aliases.yaml` (darwin). See <https://k9scli.io/topics/aliases/> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # Use pp as an alias for Pod
  pp = "v1/pods";
}
```

**Declared in:** [home-manager/modules/programs/k9s.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/k9s.nix)

## `programs.k9s.hotKeys`

Hotkeys written to `$XDG_CONFIG_HOME/k9s/hotkeys.yaml` (linux) or `Library/Application Support/k9s/hotkeys.yaml` (darwin). See <https://k9scli.io/topics/hotkeys/> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  shift-0 = {
    command = "pods";
    description = "Viewing pods";
    shortCut = "Shift-0";
  };
}
```

**Declared in:** [home-manager/modules/programs/k9s.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/k9s.nix)

## `programs.k9s.jumps`

Resource jumps written to `$XDG_CONFIG_HOME/k9s/jumps.yaml` (linux) or `Library/Application Support/k9s/jumps.yaml` (darwin). See <https://github.com/derailed/k9s#resource-jumps> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "argoproj.io/v1alpha1/applications" = {
    labelSelector = "app.kubernetes.io/instance={{.metadata.name}}";
    targetGVR = "apps/v1/deployments";
  };
}
```

**Declared in:** [home-manager/modules/programs/k9s.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/k9s.nix)

## `programs.k9s.plugins`

Plugins written to `$XDG_CONFIG_HOME/k9s/plugins.yaml (linux)` or `Library/Application Support/k9s/plugins.yaml` (darwin). See <https://k9scli.io/topics/plugins/> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # Defines a plugin to provide a `ctrl-l` shortcut to
  # tail the logs while in pod view.
  fred = {
    shortCut = "Ctrl-L";
    description = "Pod logs";
    scopes = [ "po" ];
    command = "kubectl";
    background = false;
    args = [
      "logs"
      "-f"
      "$NAME"
      "-n"
      "$NAMESPACE"
      "--context"
      "$CLUSTER"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/k9s.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/k9s.nix)

## `programs.k9s.settings`

Configuration written to `$XDG_CONFIG_HOME/k9s/config.yaml` (linux) or `Library/Application Support/k9s/config.yaml` (darwin), See <https://k9scli.io/topics/config/> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
k9s = {
  refreshRate = 2;
};
```

**Declared in:** [home-manager/modules/programs/k9s.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/k9s.nix)

## `programs.k9s.skins`

Skin files written to `$XDG_CONFIG_HOME/k9s/skins/` (linux) or `Library/Application Support/k9s/skins/` (darwin). See <https://k9scli.io/topics/skins/> for supported values.

**Type:** `attribute set of (YAML 1.1 value or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  my_blue_skin = {
    k9s = {
      body = {
        fgColor = "dodgerblue";
      };
    };
  };
  my_red_skin = ./red_skin.yaml;
}
```

**Declared in:** [home-manager/modules/programs/k9s.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/k9s.nix)

## `programs.k9s.views`

Resource column views written to `$XDG_CONFIG_HOME/k9s/views.yaml (linux)` or `Library/Application Support/k9s/views.yaml` (darwin). See <https://k9scli.io/topics/columns/> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "v1/pods" = {
    columns = [
      "AGE"
      "NAMESPACE"
      "NAME"
      "IP"
      "NODE"
      "STATUS"
      "READY"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/k9s.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/k9s.nix)
