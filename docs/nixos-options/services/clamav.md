---
title: "services.clamav"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.clamav"
license: "MIT"
options: 17
---

# services.clamav

## `services.clamav.package`

The clamav package to use.

**Type:** `package`

**Default:**

```nix
pkgs.clamav
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.clamonacc.enable`

Whether to enable ClamAV on-access scanner.

The settings for ClamAV's on-access scanner is configured in `clamd.conf` via `services.clamav.daemon.settings`. Refer to <https://docs.clamav.net/manual/OnAccess.html> on how to configure it.

Example to scan `/home/foo/Downloads` (and block access until scanning is completed) would be:

```
services.clamav = {
  daemon.enable = true;
  clamonacc.enable = true;

  daemon.settings = {
    OnAccessPrevention = true;
    OnAccessIncludePath = "/home/foo/Downloads";
  };
};
```

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.daemon.enable`

Whether to enable ClamAV clamd daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.daemon.settings`

ClamAV configuration. Refer to <https://linux.die.net/man/5/clamd.conf>, for details on supported values.

**Type:** `attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.fangfrisch.enable`

Whether to enable ClamAV fangfrisch updater.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.fangfrisch.interval`

How often fangfrisch is invoked. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.fangfrisch.sanesecurity.enable`

Whether to enable the Sanesecurity signature provider.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.fangfrisch.settings`

fangfrisch configuration. Refer to <https://rseichter.github.io/fangfrisch/#_configuration>, for details on supported values.

The Sanesecurity provider is enabled by default. The URLhaus provider is enabled when [`services.clamav.fangfrisch.urlhaus.authKeyFile`](#servicesclamavfangfrischurlhausauthkeyfile) is set. The URLhaus export may exceed fangfrisch's default 10 MiB size limit, in which case `urlhaus.max_size` has to be raised.

Values set here end up world-readable in the Nix store, so URLhaus keys belong in [`services.clamav.fangfrisch.urlhaus.authKeyFile`](#servicesclamavfangfrischurlhausauthkeyfile) rather than in `urlhaus.auth_key`.

**Type:** `open submodule of attribute set of attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  securiteinfo = {
    customer_id = "your customer_id";
    enabled = "yes";
  };
}
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.fangfrisch.urlhaus.enable`

Whether to enable the URLhaus signature provider. This only provides the default for `services.clamav.fangfrisch.settings.urlhaus.enabled`, so an explicit value there wins; enabling the provider here while disabling it in the settings is an evaluation error.

**Type:** `boolean`

**Default:**

```nix
config.services.clamav.fangfrisch.urlhaus.authKeyFile != null
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.fangfrisch.urlhaus.authKeyFile`

File containing a personal URLhaus authentication key, obtainable from <https://urlhaus.abuse.ch/>. fangfrisch requires such a key since version 1.9.3.

The file is passed to the service with systemd's `LoadCredential=` and only ever written to a runtime copy of the configuration, never to the Nix store. Setting this enables [`services.clamav.fangfrisch.urlhaus.enable`](#servicesclamavfangfrischurlhausenable).

Note that fangfrisch logs the full request URL when a download fails, and the key is part of that URL, so an invalid or expired key ends up in the journal. Keep that in mind when the journal is shipped off-host.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/urlhaus-auth-key"
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.scanner.enable`

Whether to enable ClamAV scanner.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.scanner.interval`

How often clamdscan is invoked. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format. By default this runs using 10 cores at most, be sure to run it at a time of low traffic.

**Type:** `string`

**Default:**

```nix
"*-*-* 04:00:00"
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.scanner.scanDirectories`

List of directories to scan. The default includes everything I could think of that is valid for nixos. Feel free to contribute a PR to add to the default if you see something missing.

**Type:** `list of string`

**Default:**

```nix
[
  "/home"
  "/var/lib"
  "/tmp"
  "/etc"
  "/var/tmp"
]
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.updater.enable`

Whether to enable ClamAV freshclam updater.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.updater.frequency`

Number of database checks per day.

**Type:** `signed integer`

**Default:**

```nix
12
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.updater.interval`

How often freshclam is invoked. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)

## `services.clamav.updater.settings`

freshclam configuration. Refer to <https://linux.die.net/man/5/freshclam.conf>, for details on supported values.

**Type:** `attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/clamav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/clamav.nix)
