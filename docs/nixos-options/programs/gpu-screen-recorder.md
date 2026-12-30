---
title: "programs.gpu-screen-recorder"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.gpu-screen-recorder"
license: "MIT"
options: 7
---

# programs.gpu-screen-recorder

## `programs.gpu-screen-recorder.enable`

Whether to enable gpu-screen-recorder and setcap wrappers for promptless recording.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/gpu-screen-recorder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gpu-screen-recorder.nix)

## `programs.gpu-screen-recorder.package`

The gpu-screen-recorder package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gpu-screen-recorder
```

**Declared in:** [nixos/modules/programs/gpu-screen-recorder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gpu-screen-recorder.nix)

## `programs.gpu-screen-recorder.gtk.enable`

Whether to enable the GPU Screen Recorder GTK frontend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/gpu-screen-recorder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gpu-screen-recorder.nix)

## `programs.gpu-screen-recorder.gtk.package`

The gpu-screen-recorder-gtk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gpu-screen-recorder-gtk
```

**Declared in:** [nixos/modules/programs/gpu-screen-recorder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gpu-screen-recorder.nix)

## `programs.gpu-screen-recorder.ui.enable`

Whether to enable the GPU Screen Recorder overlay UI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/gpu-screen-recorder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gpu-screen-recorder.nix)

## `programs.gpu-screen-recorder.ui.package`

The gpu-screen-recorder-ui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gpu-screen-recorder-ui
```

**Declared in:** [nixos/modules/programs/gpu-screen-recorder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gpu-screen-recorder.nix)

## `programs.gpu-screen-recorder.ui.notifPackage`

The gpu-screen-recorder-notification package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gpu-screen-recorder-notification
```

**Declared in:** [nixos/modules/programs/gpu-screen-recorder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gpu-screen-recorder.nix)
