---
title: "programs.vscode"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.vscode"
license: "MIT"
options: 5
---

# programs.vscode

## `programs.vscode.enable`

Whether to enable VSCode editor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/vscode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vscode.nix)

## `programs.vscode.package`

The vscode package to use. The final package will be customized with extensions from [`programs.vscode.extensions`](#programsvscodeextensions)

**Type:** `package`

**Default:**

```nix
pkgs.vscode
```

**Declared in:** [nixos/modules/programs/vscode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vscode.nix)

## `programs.vscode.defaultEditor`

When enabled, configures VSCode to be the default editor using the EDITOR environment variable.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/vscode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vscode.nix)

## `programs.vscode.enterprisePolicies`

System-wide policies for VSCode in `/etc/vscode/policy.json`. See <https://code.visualstudio.com/docs/setup/enterprise#_centrally-manage-vs-code-settings> for more information.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "UpdateMode" = "none";
  "TelemetryLevel" = "off";
}
```

**Declared in:** [nixos/modules/programs/vscode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vscode.nix)

## `programs.vscode.extensions`

List of extensions to install.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs.vscode-extensions; [
  bbenoist.nix
  golang.go
  twxs.cmake
]
```

**Declared in:** [nixos/modules/programs/vscode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vscode.nix)
