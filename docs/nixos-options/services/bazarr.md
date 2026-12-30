---
title: "services.bazarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bazarr"
license: "MIT"
options: 10
---

# services.bazarr

## `services.bazarr.enable`

Whether to enable bazarr, a subtitle manager for Sonarr and Radarr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)

## `services.bazarr.package`

The bazarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bazarr
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)

## `services.bazarr.dataDir`

The directory where Bazarr stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/bazarr"
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)

## `services.bazarr.group`

Group under which bazarr runs.

**Type:** `string`

**Default:**

```nix
"bazarr"
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)

## `services.bazarr.openFirewall`

Open ports in the firewall for the bazarr web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)

## `services.bazarr.settings`

Bazarr configuration. Settings are emitted as `DYNACONF_*` environment variables at startup, overriding any value previously written by Bazarr's web UI to `config.yaml`.

Use `_secret` to load values from files via systemd's `LoadCredential=`. Secret contents are exported into Bazarr's environment at service start, as either a string or a list of strings.

**Type:** `open submodule of (JSON value, where an attribute value may instead be an attribute-tagged union with choices: _secret)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  auth = {
    apikey = {
      _secret = "/run/secrets/bazarr-apikey";
    };
  };
  general = {
    instance_name = "NixOS Bazarr";
    port = 12345;
  };
  translator = {
    gemini_keys = {
      _secret = [
        "/run/secrets/bazarr-gemini-key-0"
        "/run/secrets/bazarr-gemini-key-1"
      ];
    };
  };
}
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)

## `services.bazarr.settings.analytics.enabled`

Whether to enable sending anonymous usage statistics to Bazarr's developers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)

## `services.bazarr.settings.general.auto_update`

Whether Bazarr self-updates. Always `false`, because the package is managed by Nix.

**Type:** `boolean` (read only)

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)

## `services.bazarr.settings.general.port`

Port on which the Bazarr web interface listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6767
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)

## `services.bazarr.user`

User account under which bazarr runs.

**Type:** `string`

**Default:**

```nix
"bazarr"
```

**Declared in:** [nixos/modules/services/misc/bazarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bazarr.nix)
