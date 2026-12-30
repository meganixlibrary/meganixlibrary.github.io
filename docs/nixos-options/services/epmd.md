---
title: "services.epmd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.epmd"
license: "MIT"
options: 3
---

# services.epmd

## `services.epmd.enable`

Whether to enable socket activation for Erlang Port Mapper Daemon (epmd), which acts as a name server on all hosts involved in distributed Erlang computations.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/epmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/epmd.nix)

## `services.epmd.package`

The erlang package to use.

**Type:** `package`

**Default:**

```nix
pkgs.beamPackages.erlang
```

**Declared in:** [nixos/modules/services/networking/epmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/epmd.nix)

## `services.epmd.listenStream`

the listenStream used by the systemd socket. see <https://www.freedesktop.org/software/systemd/man/systemd.socket.html#ListenStream=> for more information. use this to change the port epmd will run on. if not defined, epmd will use "\[::\]:4369"

**Type:** `string or list of string`

**Default:**

```nix
"[::]:4369"
```

**Declared in:** [nixos/modules/services/networking/epmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/epmd.nix)
