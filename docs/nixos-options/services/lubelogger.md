---
title: "services.lubelogger"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lubelogger"
license: "MIT"
options: 10
---

# services.lubelogger

## `services.lubelogger.enable`

Whether to enable LubeLogger, a self-hosted, open-source, web-based vehicle maintenance and fuel milage tracker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)

## `services.lubelogger.package`

The lubelogger package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lubelogger
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)

## `services.lubelogger.dataDir`

Path to LubeLogger config and metadata inside of `/var/lib/`.

**Type:** `string`

**Default:**

```nix
"lubelogger"
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)

## `services.lubelogger.environmentFile`

Path to a file containing extra LubeLogger config options in the systemd `EnvironmentFile` format. Refer to the [documentation](https://docs.lubelogger.com/Advanced/Environment%20Variables) for supported options.

This can be used to pass secrets to LubeLogger without putting them in the Nix store.

For example, to set an SMTP password, point `environmentFile` at a file containing:

```
MailConfig__Password=<pass>
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/lubelogger"
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)

## `services.lubelogger.group`

Group under which LubeLogger runs.

**Type:** `string`

**Default:**

```nix
"lubelogger"
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)

## `services.lubelogger.listenAddress`

The address LubeLogger will listen on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)

## `services.lubelogger.openFirewall`

Open ports in the firewall for the LubeLogger web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)

## `services.lubelogger.port`

The TCP port LubeLogger will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)

## `services.lubelogger.settings`

Additional configuration for LubeLogger, see <https://docs.lubelogger.com/Environment%20Variables> for supported values.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LUBELOGGER_ALLOWED_FILE_EXTENSIONS = "";
  LUBELOGGER_LOGO_URL = "";
}
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)

## `services.lubelogger.user`

User account under which LubeLogger runs.

**Type:** `string`

**Default:**

```nix
"lubelogger"
```

**Declared in:** [nixos/modules/services/web-apps/lubelogger.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lubelogger.nix)
