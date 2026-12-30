---
title: "services.goatcounter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.goatcounter"
license: "MIT"
options: 6
---

# services.goatcounter

## `services.goatcounter.enable`

Whether to enable goatcounter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/goatcounter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goatcounter.nix)

## `services.goatcounter.package`

The goatcounter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.goatcounter
```

**Declared in:** [nixos/modules/services/web-apps/goatcounter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goatcounter.nix)

## `services.goatcounter.address`

Web interface address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/goatcounter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goatcounter.nix)

## `services.goatcounter.extraArgs`

List of extra arguments to be passed to goatcounter cli. See `goatcounter help serve` for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/goatcounter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goatcounter.nix)

## `services.goatcounter.port`

Web interface port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8081
```

**Declared in:** [nixos/modules/services/web-apps/goatcounter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goatcounter.nix)

## `services.goatcounter.proxy`

Whether Goatcounter service is running behind a reverse proxy. Will listen for HTTPS if `false`. Refer to [documentation](https://github.com/arp242/goatcounter?tab=readme-ov-file#running) for more details.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/goatcounter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goatcounter.nix)
