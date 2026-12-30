---
title: "services.geoipupdate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.geoipupdate"
license: "MIT"
options: 7
---

# services.geoipupdate

## `services.geoipupdate.enable`

Whether to enable periodic downloading of GeoIP databases using geoipupdate .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/geoipupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/geoipupdate.nix)

## `services.geoipupdate.interval`

Update the GeoIP databases at this time / interval. The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/services/misc/geoipupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/geoipupdate.nix)

## `services.geoipupdate.settings`

geoipupdate configuration options. See <https://github.com/maxmind/geoipupdate/blob/main/doc/GeoIP.conf.md> for a full list of available options.

Settings containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to. See the example to get a better picture of this: in the resulting `GeoIP.conf` file, the `ProxyUserPassword` key will be set to the contents of the `/run/keys/proxy_pass` file.

**Type:** `open submodule of attribute set of (string or signed integer or boolean or list of (string or signed integer or boolean))`

**Example:**

```nix
{
  AccountID = 200001;
  DatabaseDirectory = "/var/lib/GeoIP";
  LicenseKey = { _secret = "/run/keys/maxmind_license_key"; };
  Proxy = "10.0.0.10:8888";
  ProxyUserPassword = { _secret = "/run/keys/proxy_pass"; };
}
```

**Declared in:** [nixos/modules/services/misc/geoipupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/geoipupdate.nix)

## `services.geoipupdate.settings.AccountID`

Your MaxMind account ID.

**Type:** `signed integer`

**Declared in:** [nixos/modules/services/misc/geoipupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/geoipupdate.nix)

## `services.geoipupdate.settings.DatabaseDirectory`

The directory to store the database files in. The directory will be automatically created, the owner changed to `geoip` and permissions set to world readable. This applies if the directory already exists as well, so don't use a directory with sensitive contents.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/GeoIP"
```

**Example:**

```nix
"/run/GeoIP"
```

**Declared in:** [nixos/modules/services/misc/geoipupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/geoipupdate.nix)

## `services.geoipupdate.settings.EditionIDs`

List of database edition IDs. This includes new string IDs like `GeoIP2-City` and old numeric IDs like `106`.

**Type:** `list of (string or signed integer)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "GeoLite2-ASN"
  "GeoLite2-City"
  "GeoLite2-Country"
]
```

**Declared in:** [nixos/modules/services/misc/geoipupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/geoipupdate.nix)

## `services.geoipupdate.settings.LicenseKey`

A file containing the MaxMind license key.

Always handled as a secret whether the value is wrapped in a `{ _secret = ...; }` attrset or not (refer to [`services.geoipupdate.settings`](#servicesgeoipupdatesettings) for details).

**Type:** `absolute path or attribute set of absolute path`

**Declared in:** [nixos/modules/services/misc/geoipupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/geoipupdate.nix)
