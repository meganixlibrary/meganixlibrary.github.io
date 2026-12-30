---
title: "services.pihole-web"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pihole-web"
license: "MIT"
options: 4
---

# services.pihole-web

## `services.pihole-web.enable`

Whether to enable Pi-hole dashboard.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/pihole-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pihole-web.nix)

## `services.pihole-web.package`

The pihole-web package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pihole-web
```

**Declared in:** [nixos/modules/services/web-apps/pihole-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pihole-web.nix)

## `services.pihole-web.hostName`

Domain name for the website.

**Type:** `string`

**Default:**

```nix
"pi.hole"
```

**Declared in:** [nixos/modules/services/web-apps/pihole-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pihole-web.nix)

## `services.pihole-web.ports`

Port(s) for the webserver to serve on.

If provided as a string, optionally append suffixes to control behaviour:

- `o`: to make the port is optional - failure to bind will not be an error.
- `s`: for the port to be used for SSL.
- `r`: for a non-SSL port to redirect to the first available SSL port.

**Type:** `list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or string or (submodule))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "80r"
  "443s"
]
```

**Declared in:** [nixos/modules/services/web-apps/pihole-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pihole-web.nix)
