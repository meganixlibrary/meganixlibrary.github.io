---
title: "programs.java"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.java"
license: "MIT"
options: 3
---

# programs.java

## `programs.java.enable`

Install and setup the Java development kit.

> **Note:** This adds JAVA_HOME to the global environment, by sourcing the jdk's setup-hook on shell init. It is equivalent to starting a shell through 'nix-shell -p jdk', or roughly the following system-wide configuration:
>
> ```
> environment.variables.JAVA_HOME = ${pkgs.jdk.home}/lib/openjdk;
> environment.systemPackages = [ pkgs.jdk ];
> ```

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/java.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/java.nix)

## `programs.java.package`

The jdk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk
```

**Example:**

```nix
jre
```

**Declared in:** [nixos/modules/programs/java.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/java.nix)

## `programs.java.binfmt`

Whether to enable binfmt to execute java jar's and classes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/java.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/java.nix)
