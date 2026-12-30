---
title: "services.cliproxyapi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cliproxyapi"
license: "MIT"
options: 9
---

# services.cliproxyapi

## `services.cliproxyapi.enable`

Whether to enable CLIProxyAPI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/cliproxyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cliproxyapi.nix)

## `services.cliproxyapi.package`

The cliproxyapi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cliproxyapi
```

**Declared in:** [nixos/modules/services/misc/cliproxyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cliproxyapi.nix)

## `services.cliproxyapi.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/cliproxyapi.env"
```

**Declared in:** [nixos/modules/services/misc/cliproxyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cliproxyapi.nix)

## `services.cliproxyapi.group`

Group under which CLIProxyAPI runs.

**Type:** `string`

**Default:**

```nix
"cliproxyapi"
```

**Declared in:** [nixos/modules/services/misc/cliproxyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cliproxyapi.nix)

## `services.cliproxyapi.openFirewall`

Whether to open the firewall for [`services.cliproxyapi.settings.server.port`](#servicescliproxyapisettingsserverport).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/cliproxyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cliproxyapi.nix)

## `services.cliproxyapi.settings`

Configuration for CLIProxyAPI. See the [example configuration](https://github.com/router-for-me/CLIProxyAPI/blob/main/config.example.yaml) for available options. Secret values can be loaded from files using `._secret = "/path/to/secret";`.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  server = {
    host = "127.0.0.1";
    port = 8317;
  };
  access.api-keys = [ { _secret = "/run/secrets/cliproxyapi-api-key"; } ];
  management.secret-key._secret = "/run/secrets/cliproxyapi-management-key";
}
```

**Declared in:** [nixos/modules/services/misc/cliproxyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cliproxyapi.nix)

## `services.cliproxyapi.settings.oauth.auth-dir`

Directory where OAuth tokens are stored.

**Type:** `string`

**Default:**

```nix
"/var/lib/cliproxyapi"
```

**Declared in:** [nixos/modules/services/misc/cliproxyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cliproxyapi.nix)

## `services.cliproxyapi.settings.server.port`

Port on which CLIProxyAPI listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8317
```

**Declared in:** [nixos/modules/services/misc/cliproxyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cliproxyapi.nix)

## `services.cliproxyapi.user`

User account under which CLIProxyAPI runs.

**Type:** `string`

**Default:**

```nix
"cliproxyapi"
```

**Declared in:** [nixos/modules/services/misc/cliproxyapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cliproxyapi.nix)
