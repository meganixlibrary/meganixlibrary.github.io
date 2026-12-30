---
title: "services.geoclue2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.geoclue2"
license: "MIT"
options: 23
---

# services.geoclue2

## `services.geoclue2.enable`

Whether to enable GeoClue 2 daemon, a DBus service that provides location information for accessing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.enable3G`

Whether to enable 3G source.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.enableCDMA`

Whether to enable CDMA source.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.enableDemoAgent`

Whether to use the GeoClue demo agent. This should be overridden by desktop environments that provide their own agent.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.enableModemGPS`

Whether to enable Modem-GPS source.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.enableNmea`

Whether to fetch location from NMEA sources on local network.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.enableStatic`

Whether to enable the static source. This source defines a fixed location using the `staticLatitude`, `staticLongitude`, `staticAltitude`, and `staticAccuracy` options.

Setting `enableStatic` to true will disable all other sources, to prevent conflicts. Use `lib.mkForce true` when enabling other sources if for some reason you want to override this.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.enableWifi`

Whether to enable WiFi source.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.package`

The geoclue2 package to use

**Type:** `package`

**Default:**

```nix
pkgs.geoclue2
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.appConfig`

Specify extra settings per application.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
"com.github.app" = {
  isAllowed = true;
  isSystem = true;
  users = [ "300" ];
};
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.appConfig.<name>.desktopID`

Desktop ID of the application.

**Type:** `string`

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.appConfig.<name>.isAllowed`

Whether the application will be allowed access to location information.

**Type:** `boolean`

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.appConfig.<name>.isSystem`

Whether the application is a system component or not.

**Type:** `boolean`

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.appConfig.<name>.users`

List of UIDs of all users for which this application is allowed location info access, Defaults to an empty string to allow it for all users.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.geoProviderUrl`

The url to the wifi GeoLocation Service.

**Type:** `string`

**Default:**

```nix
"https://api.beacondb.net/v1/geolocate"
```

**Example:**

```nix
"https://www.googleapis.com/geolocation/v1/geolocate?key=YOUR_KEY"
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.staticAccuracy`

Accuracy radius in meters to use for the static source.

**Type:** `positive integer or floating point number, meaning >0`

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.staticAltitude`

Altitude in meters to use for the static source.

**Type:** `signed integer or floating point number`

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.staticLatitude`

Latitude to use for the static source. Defaults to `location.latitude`.

**Type:** `integer or floating point number between -90 and 90 (both inclusive)`

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.staticLongitude`

Longitude to use for the static source. Defaults to `location.longitude`.

**Type:** `integer or floating point number between -180 and 180 (both inclusive)`

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.submissionNick`

A nickname to submit network data with. Must be 2-32 characters long.

**Type:** `string`

**Default:**

```nix
"geoclue"
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.submissionUrl`

The url to submit data to a GeoLocation Service.

**Type:** `string`

**Default:**

```nix
"https://api.beacondb.net/v2/geosubmit"
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.submitData`

Whether to submit data to a GeoLocation Service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)

## `services.geoclue2.whitelistedAgents`

Desktop IDs (without the .desktop extension) of whitelisted agents.

**Type:** `list of string`

**Default:**

```nix
[
  "gnome-shell"
  "io.elementary.desktop.agent-geoclue2"
]
```

**Declared in:** [nixos/modules/services/desktops/geoclue2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/geoclue2.nix)
