---
title: "services.gitwatch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gitwatch"
license: "MIT"
options: 7
---

# services.gitwatch

## `services.gitwatch`

A set of git repositories to watch for. See [gitwatch](https://github.com/gitwatch/gitwatch) for more.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  disabled-repo = {
    branch = "autobranch";
    enable = false;
    path = "/home/user/disabled-project";
    remote = "git@github.com:me/my-old-project.git";
    user = "user";
  };
  my-repo = {
    enable = true;
    message = "Auto-commit by gitwatch on %d";
    path = "/home/user/watched-project";
    remote = "git@github.com:me/my-project.git";
    user = "user";
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/gitwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gitwatch.nix)

## `services.gitwatch.<name>.enable`

Whether to enable watching for repo.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/gitwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gitwatch.nix)

## `services.gitwatch.<name>.branch`

Optional branch in remote repository

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/gitwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gitwatch.nix)

## `services.gitwatch.<name>.message`

Optional text to use in as commit message; all occurrences of `%d` will be replaced by formatted date/time

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/gitwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gitwatch.nix)

## `services.gitwatch.<name>.path`

The path to repo in local machine

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/gitwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gitwatch.nix)

## `services.gitwatch.<name>.remote`

Optional url of remote repository

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/gitwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gitwatch.nix)

## `services.gitwatch.<name>.user`

The name of services's user

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/monitoring/gitwatch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gitwatch.nix)
