---
title: "services.localtimed"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.localtimed"
license: "MIT"
options: 3
---

# services.localtimed

## `services.localtimed.enable`

Enable `localtimed`, a simple daemon for keeping the system timezone up-to-date based on the current location. It uses geoclue2 to determine the current location.

To avoid silent overriding by the service, if you have explicitly set a timezone, either remove it or ensure that it is set with a lower priority than the default value using `lib.mkDefault` or `lib.mkOverride`. This is to make the choice deliberate. An error will be presented otherwise.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/system/localtimed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/localtimed.nix)

## `services.localtimed.package`

The localtime package to use.

**Type:** `package`

**Default:**

```nix
pkgs.localtime
```

**Declared in:** [nixos/modules/services/system/localtimed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/localtimed.nix)

## `services.localtimed.geoclue2Package`

The Geoclue2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.geoclue2-with-demo-agent
```

**Declared in:** [nixos/modules/services/system/localtimed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/localtimed.nix)
