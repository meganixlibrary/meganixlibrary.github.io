---
title: "programs.dux-shell"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.dux-shell"
license: "MIT"
options: 10
---

# programs.dux-shell

## `programs.dux-shell.enable`

Whether to enable Dux Shell, a complete desktop shell for Wayland compositors.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)

## `programs.dux-shell.package`

The dux-shell package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dux-shell
```

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)

## `programs.dux-shell.excludePackages`

Which packages Dux Shell should exclude from its default environment.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)

## `programs.dux-shell.plugins`

Dux Shell plugins to install and enable

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DockerManager = {
    src = pkgs.fetchFromGitHub {
      owner = "LuckShiba";
      repo = "DmsDockerManager";
      rev = "v1.2.0";
      sha256 = "sha256-VoJCaygWnKpv0s0pqTOmzZnPM922qPDMHk4EPcgVnaU=";
    };
  };
  AnotherPlugin = {
    enable = true;
    src = pkgs.another-plugin;
  };
}
```

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)

## `programs.dux-shell.plugins.<name>.enable`

Whether to enable this plugin

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)

## `programs.dux-shell.plugins.<name>.src`

Source of the plugin package or path

**Type:** `package or absolute path`

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)

## `programs.dux-shell.quickshell.package`

The quickshell package to use.

**Type:** `package`

**Default:**

```nix
pkgs.quickshell
```

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)

## `programs.dux-shell.systemd.enable`

Whether to enable the Dux Shell systemd startup service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)

## `programs.dux-shell.systemd.restartIfChanged`

Whether to restart the dms.service when the Dux Shell package or configuration changes. This ensures the latest version is always running after a system rebuild.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)

## `programs.dux-shell.systemd.target`

The systemd target that will automatically start the Dux Shell service.

Common targets include:

- `graphical-session.target` for most desktop environments
- `wayland-session.target` for Wayland-specific sessions

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Declared in:** [nixos/modules/programs/wayland/dux-shell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dux-shell.nix)
