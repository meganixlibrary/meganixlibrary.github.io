---
title: "services.riemann"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.riemann"
license: "MIT"
options: 6
---

# services.riemann

## `services.riemann.enable`

Whether to enable Riemann network monitoring daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/riemann.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann.nix)

## `services.riemann.config`

Contents of the Riemann configuration file. For more complicated config you should use configFile.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/monitoring/riemann.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann.nix)

## `services.riemann.configFile`

A Riemann config file. Any files in the same directory as this file will be added to the classpath by Riemann.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/riemann.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann.nix)

## `services.riemann.configFiles`

Extra files containing Riemann configuration. These files will be loaded at runtime by Riemann (with Clojure's `load-file` function) at the end of the configuration if you use the config option, this is ignored if you use configFile.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/riemann.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann.nix)

## `services.riemann.extraClasspathEntries`

Extra entries added to the Java classpath when running Riemann.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/riemann.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann.nix)

## `services.riemann.extraJavaOpts`

Extra Java options used when launching Riemann.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/riemann.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/riemann.nix)
