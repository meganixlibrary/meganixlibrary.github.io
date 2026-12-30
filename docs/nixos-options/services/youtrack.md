---
title: "services.youtrack"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.youtrack"
license: "MIT"
options: 10
---

# services.youtrack

## `services.youtrack.enable`

Whether to enable YouTrack service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)

## `services.youtrack.package`

The youtrack package to use.

**Type:** `package`

**Default:**

```nix
pkgs.youtrack
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)

## `services.youtrack.address`

The interface youtrack will listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)

## `services.youtrack.autoUpgrade`

Whether YouTrack should auto upgrade it without showing the upgrade dialog.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)

## `services.youtrack.environmentalParameters`

Environmental configuration parameters, set imperatively. The values doesn't get removed, when removed in Nix. See <https://www.jetbrains.com/help/youtrack/server/2023.3/youtrack-java-start-parameters.html#environmental-parameters> for more information.

**Type:** `open submodule of attribute set of (signed integer or string or 16 bit unsigned integer; between 0 and 65535 (both inclusive))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  secure-mode = "tls";
}
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)

## `services.youtrack.environmentalParameters.listen-address`

The interface YouTrack will listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)

## `services.youtrack.environmentalParameters.listen-port`

The port YouTrack will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)

## `services.youtrack.generalParameters`

General configuration parameters and other JVM options. See <https://www.jetbrains.com/help/youtrack/server/2023.3/youtrack-java-start-parameters.html#general-parameters> for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-Djetbrains.youtrack.admin.restore=true"
  "-Xmx1024m"
];
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)

## `services.youtrack.statePath`

Path were the YouTrack state is stored. To this path the base version (e.g. 2023_1) of the used package will be appended.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/youtrack"
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)

## `services.youtrack.virtualHost`

Name of the nginx virtual host to use and setup. If null, do not setup anything.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/youtrack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/youtrack.nix)
