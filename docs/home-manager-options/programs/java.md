---
title: "programs.java"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/java.html"
license: "MIT"
options: 2
---

# programs.java

## `programs.java.enable`

Install the Java development kit and set the `JAVA_HOME` variable.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/java.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/java.nix)

## `programs.java.package`

The java package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk
```

**Example:**

```nix
pkgs.jre
```

**Declared in:** [home-manager/modules/programs/java.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/java.nix)
