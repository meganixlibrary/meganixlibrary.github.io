---
title: "services.pelican-wings"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pelican-wings"
license: "MIT"
options: 8
---

# services.pelican-wings

## `services.pelican-wings.enable`

Whether to enable Pelican Wings daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/pelican-wings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-wings.nix)

## `services.pelican-wings.package`

The pelican-wings package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pelican-wings
```

**Declared in:** [nixos/modules/services/misc/pelican-wings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-wings.nix)

## `services.pelican-wings.apiPort`

Port Wings listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/pelican-wings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-wings.nix)

## `services.pelican-wings.configuration`

Base Wings configuration written to the Nix store at eval time. Merged with secretConfigurationFile at runtime, with secrets taking precedence.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/pelican-wings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-wings.nix)

## `services.pelican-wings.containerBackend`

Select the container backend you want to use.

If you using `"podman"` Keep the OOM killer enabled on every server. Podman uses cgroup v2, which can't disable it, so a server with the OOM killer disabled fails to install or start with cannot disable OOM killer with cgroupv2. More information [here](https://pelican.dev/docs/wings/optional-config#running-on-podman).

**Type:** `one of "docker", "podman"`

**Default:**

```nix
"docker"
```

**Declared in:** [nixos/modules/services/misc/pelican-wings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-wings.nix)

## `services.pelican-wings.domain`

the domain to run Wings on. Must be reachable from the panel and from all clients accessing the panel

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/pelican-wings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-wings.nix)

## `services.pelican-wings.openFirewall`

Whether to enable firewall rules for Wings. Will open both the SFTP port 2022 and the apiPort. Disable if you're using a reverse proxy and open 2022 manually.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/pelican-wings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-wings.nix)

## `services.pelican-wings.secretConfigurationFile`

Path to a YAML file containing secret configuration values. Merged on top of configuration at runtime.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/misc/pelican-wings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pelican-wings.nix)
