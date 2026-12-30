---
title: "services.geoserver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.geoserver"
license: "MIT"
options: 6
---

# services.geoserver

## `services.geoserver.enable`

Whether to enable Geoserver service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/geoserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/geoserver.nix)

## `services.geoserver.package`

The geoserver package to use.

**Type:** `package`

**Default:**

```nix
pkgs.geoserver
```

**Declared in:** [nixos/modules/services/web-apps/geoserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/geoserver.nix)

## `services.geoserver.group`

The user's group.

**Type:** `string`

**Default:**

```nix
"geoserver"
```

**Declared in:** [nixos/modules/services/web-apps/geoserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/geoserver.nix)

## `services.geoserver.jettyOpts`

Any options passed to the Jetty web server via the `JETTY_OPTS` environment variable. See [startup.sh](https://github.com/geoserver/geoserver/blob/main/src/release/bin/startup.sh) for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"jetty.http.port=1234"
```

**Declared in:** [nixos/modules/services/web-apps/geoserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/geoserver.nix)

## `services.geoserver.jvmOpts`

Any options passed to the JVM via the `JAVA_OPTS` environment variable. See [startup.sh](https://github.com/geoserver/geoserver/blob/main/src/release/bin/startup.sh) for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/geoserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/geoserver.nix)

## `services.geoserver.user`

The (system) user that will run the service.

**Type:** `string`

**Default:**

```nix
"geoserver"
```

**Declared in:** [nixos/modules/services/web-apps/geoserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/geoserver.nix)
