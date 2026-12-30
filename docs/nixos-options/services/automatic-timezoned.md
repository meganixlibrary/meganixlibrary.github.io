---
title: "services.automatic-timezoned"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.automatic-timezoned"
license: "MIT"
options: 2
---

# services.automatic-timezoned

## `services.automatic-timezoned.enable`

Enable `automatic-timezoned`, simple daemon for keeping the system timezone up-to-date based on the current location. It uses geoclue2 to determine the current location and systemd-timedated to actually set the timezone.

To avoid silent overriding by the service, if you have explicitly set a timezone, either remove it or ensure that it is set with a lower priority than the default value using `lib.mkDefault` or `lib.mkOverride`. This is to make the choice deliberate. An error will be presented otherwise.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/system/automatic-timezoned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/automatic-timezoned.nix)

## `services.automatic-timezoned.package`

The automatic-timezoned package to use.

**Type:** `package`

**Default:**

```nix
pkgs.automatic-timezoned
```

**Declared in:** [nixos/modules/services/system/automatic-timezoned.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/automatic-timezoned.nix)
