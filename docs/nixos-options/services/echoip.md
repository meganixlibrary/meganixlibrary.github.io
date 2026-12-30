---
title: "services.echoip"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.echoip"
license: "MIT"
options: 8
---

# services.echoip

## `services.echoip.enable`

Whether to enable echoip.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/echoip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/echoip.nix)

## `services.echoip.enablePortLookup`

Whether to enable port lookup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/echoip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/echoip.nix)

## `services.echoip.enableReverseHostnameLookups`

Whether to enable reverse hostname lookups.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/echoip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/echoip.nix)

## `services.echoip.package`

The echoip package to use.

**Type:** `package`

**Default:**

```nix
pkgs.echoip
```

**Declared in:** [nixos/modules/services/web-apps/echoip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/echoip.nix)

## `services.echoip.extraArgs`

Extra command line arguments to pass to echoip. See <https://github.com/mpolden/echoip> for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/echoip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/echoip.nix)

## `services.echoip.listenAddress`

The address echoip should listen on

**Type:** `string`

**Default:**

```nix
":8080"
```

**Example:**

```nix
"127.0.0.1:8000"
```

**Declared in:** [nixos/modules/services/web-apps/echoip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/echoip.nix)

## `services.echoip.remoteIpHeader`

Header to trust for remote IP, if present

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"X-Real-IP"
```

**Declared in:** [nixos/modules/services/web-apps/echoip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/echoip.nix)

## `services.echoip.virtualHost`

Name of the nginx virtual host to use and setup. If null, do not setup anything.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/echoip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/echoip.nix)
