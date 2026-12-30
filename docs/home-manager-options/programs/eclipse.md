---
title: "programs.eclipse"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/eclipse.html"
license: "MIT"
options: 5
---

# programs.eclipse

## `programs.eclipse.enable`

Whether to enable Eclipse.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/eclipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eclipse.nix)

## `programs.eclipse.enableLombok`

Whether to enable the Lombok Java Agent in Eclipse. This is necessary to use the Lombok class annotations.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/eclipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eclipse.nix)

## `programs.eclipse.package`

The eclipse package to use.

**Type:** `package`

**Default:**

```nix
pkgs.eclipses.eclipse-platform
```

**Example:**

```nix
pkgs.eclipses.eclipse-java
```

**Declared in:** [home-manager/modules/programs/eclipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eclipse.nix)

## `programs.eclipse.jvmArgs`

JVM arguments to use for the Eclipse process.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/eclipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eclipse.nix)

## `programs.eclipse.plugins`

Plugins that should be added to Eclipse.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/eclipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eclipse.nix)
