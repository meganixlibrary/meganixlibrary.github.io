---
title: "services.fcgiwrap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fcgiwrap"
license: "MIT"
options: 9
---

# services.fcgiwrap

## `services.fcgiwrap.instances`

Configuration for fcgiwrap instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-servers/fcgiwrap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/fcgiwrap.nix)

## `services.fcgiwrap.instances.<name>.process.group`

Group as which this instance of fcgiwrap will be run.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/fcgiwrap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/fcgiwrap.nix)

## `services.fcgiwrap.instances.<name>.process.prefork`

Number of processes to prefork.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/web-servers/fcgiwrap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/fcgiwrap.nix)

## `services.fcgiwrap.instances.<name>.process.user`

User as which this instance of fcgiwrap will be run. Set to `null` (the default) to use a dynamically allocated user.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/fcgiwrap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/fcgiwrap.nix)

## `services.fcgiwrap.instances.<name>.socket.address`

Socket address. In case of a UNIX socket, this should be its filesystem path.

**Type:** `string`

**Default:**

```nix
"/run/fcgiwrap-‹name›.sock"
```

**Example:**

```nix
"1.2.3.4:5678"
```

**Declared in:** [nixos/modules/services/web-servers/fcgiwrap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/fcgiwrap.nix)

## `services.fcgiwrap.instances.<name>.socket.group`

Group to be set as owner of the UNIX socket.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/fcgiwrap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/fcgiwrap.nix)

## `services.fcgiwrap.instances.<name>.socket.mode`

Mode to be set on the UNIX socket. Defaults to private to the socket's owner.

**Type:** `null or string`

**Default:**

```nix
if config.socket.type == "unix" then "0600" else null
```

**Declared in:** [nixos/modules/services/web-servers/fcgiwrap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/fcgiwrap.nix)

## `services.fcgiwrap.instances.<name>.socket.type`

Socket type: 'unix', 'tcp' or 'tcp6'.

**Type:** `one of "unix", "tcp", "tcp6"`

**Default:**

```nix
"unix"
```

**Declared in:** [nixos/modules/services/web-servers/fcgiwrap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/fcgiwrap.nix)

## `services.fcgiwrap.instances.<name>.socket.user`

User to be set as owner of the UNIX socket.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/fcgiwrap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/fcgiwrap.nix)
