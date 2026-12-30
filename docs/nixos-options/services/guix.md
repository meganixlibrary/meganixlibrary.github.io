---
title: "services.guix"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.guix"
license: "MIT"
options: 17
---

# services.guix

## `services.guix.enable`

Whether to enable Guix build daemon service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.package`

The guix package to use. It should contain `guix-daemon` and `guix` executable.

**Type:** `package`

**Default:**

```nix
pkgs.guix
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.extraArgs`

Extra flags to pass to the Guix daemon service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--max-jobs=4"
  "--debug"
]
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.gc.enable`

Whether to enable automatic garbage collection service for Guix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.gc.dates`

How often the garbage collection occurs. This takes the time format from [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"03:15"
```

**Example:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.gc.extraArgs`

List of arguments to be passed to `guix gc`.

When given no option, it will try to collect all garbage which is often inconvenient so it is recommended to set [some options](https://guix.gnu.org/en/manual/en/html_node/Invoking-guix-gc.html).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--delete-generations=1m"
  "--free-space=10G"
  "--optimize"
]
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.group`

The group of the Guix build user pool.

**Type:** `string`

**Default:**

```nix
"guixbuild"
```

**Example:**

```nix
"guixbuild"
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.nrBuildUsers`

Number of Guix build users to be used in the build pool.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10
```

**Example:**

```nix
20
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.publish.enable`

Whether to enable substitute server for your Guix store directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.publish.extraArgs`

Extra flags to pass to the substitute server.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--compression=zstd:6"
  "--discover=no"
]
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.publish.generateKeyPair`

Whether to generate signing keys in `/etc/guix` which are required to initialize a substitute server. Otherwise, `--public-key=$FILE` and `--private-key=$FILE` can be passed in [`services.guix.publish.extraArgs`](#servicesguixpublishextraargs).

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.publish.port`

Port of the substitute server to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8181
```

**Example:**

```nix
8200
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.publish.user`

Name of the user to change once the server is up.

**Type:** `string`

**Default:**

```nix
"guix-publish"
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.stateDir`

The state directory where Guix service will store its data such as its user-specific profiles, cache, and state files.

> **Warning:** Changing it to something other than the default will rebuild the package.

**Type:** `absolute path`

**Default:**

```nix
"/var"
```

**Example:**

```nix
"/gnu/var"
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.storeDir`

The store directory where the Guix service will serve to/from. Take note Guix cannot take advantage of substitutes if you set it something other than `/gnu/store` since most of the cached builds are assumed to be in there.

> **Warning:** This will also recompile all packages because the normal cache no longer applies.

**Type:** `absolute path`

**Default:**

```nix
"/gnu/store"
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.substituters.authorizedKeys`

A list of signing keys for each substitute server to be authorized as a source of substitutes. Without this, the listed substitute servers from [`services.guix.substituters.urls`](#servicesguixsubstitutersurls) would be ignored [with some exceptions](https://guix.gnu.org/manual/en/html_node/Substitute-Authentication.html).

**Type:** `list of absolute path`

**Default:**

```nix
''
  The packaged signing keys from {option}`services.guix.package`.
''
```

**Example:**

```nix
options.services.guix.substituters.authorizedKeys.default ++ [
  (builtins.fetchurl {
    url = "https://guix.example.com/signing-key.pub";
  })

  (builtins.fetchurl {
    url = "https://guix.example.org/static/signing-key.pub";
  })
]
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)

## `services.guix.substituters.urls`

A list of substitute servers' URLs for the Guix daemon to download substitutes from.

**Type:** `list of string`

**Default:**

```nix
[
  "https://ci.guix.gnu.org"
  "https://bordeaux.guix.gnu.org"
  "https://berlin.guix.gnu.org"
]
```

**Example:**

```nix
options.services.guix.substituters.urls.default ++ [
  "https://guix.example.com"
  "https://guix.example.org"
]
```

**Declared in:** [nixos/modules/services/misc/guix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/guix)
