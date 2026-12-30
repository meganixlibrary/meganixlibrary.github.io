---
title: "services.htpdate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.htpdate"
license: "MIT"
options: 4
---

# services.htpdate

## `services.htpdate.enable`

Enable htpdate daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/htpdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/htpdate.nix)

## `services.htpdate.extraOptions`

Additional command line arguments to pass to htpdate.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/htpdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/htpdate.nix)

## `services.htpdate.proxy`

HTTP proxy used for requests.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"127.0.0.1:8118"
```

**Declared in:** [nixos/modules/services/networking/htpdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/htpdate.nix)

## `services.htpdate.servers`

HTTP servers to use for time synchronization.

**Type:** `list of string`

**Default:**

```nix
[
  "www.google.com"
]
```

**Declared in:** [nixos/modules/services/networking/htpdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/htpdate.nix)
