---
title: "services.ntfy-sh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ntfy-sh"
license: "MIT"
options: 8
---

# services.ntfy-sh

## `services.ntfy-sh.enable`

Whether to enable [ntfy-sh](https://ntfy.sh), a push notification service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/ntfy-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ntfy-sh.nix)

## `services.ntfy-sh.package`

The ntfy-sh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ntfy-sh
```

**Declared in:** [nixos/modules/services/misc/ntfy-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ntfy-sh.nix)

## `services.ntfy-sh.environmentFile`

Path to a file containing extra ntfy environment variables in the systemd `EnvironmentFile` format. Refer to the [documentation](https://docs.ntfy.sh/config/) for config options.

This can be used to pass secrets such as creating declarative users or token without putting them in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/ntfy"
```

**Declared in:** [nixos/modules/services/misc/ntfy-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ntfy-sh.nix)

## `services.ntfy-sh.nginx.enable`

Whether to set up an nginx virtual host.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/ntfy-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ntfy-sh.nix)

## `services.ntfy-sh.nginx.port`

Internal port for ntfy to listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2586
```

**Declared in:** [nixos/modules/services/misc/ntfy-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ntfy-sh.nix)

## `services.ntfy-sh.nginx.virtualHost`

Virtual host to use for nginx.

**Type:** `non-empty string`

**Example:**

```nix
"push.example.com"
```

**Declared in:** [nixos/modules/services/misc/ntfy-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ntfy-sh.nix)

## `services.ntfy-sh.settings`

Configuration for ntfy.sh, supported values are [here](https://ntfy.sh/docs/config/#config-options).

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  listen-http = ":8080";
}
```

**Declared in:** [nixos/modules/services/misc/ntfy-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ntfy-sh.nix)

## `services.ntfy-sh.settings.base-url`

Public facing base URL of the service

This setting is required for any of the following features:

- attachments (to return a download URL)
- e-mail sending (for the topic URL in the email footer)
- iOS push notifications for self-hosted servers (to calculate the Firebase poll_request topic)
- Matrix Push Gateway (to validate that the pushkey is correct)

**Type:** `string`

**Example:**

```nix
"https://ntfy.example"
```

**Declared in:** [nixos/modules/services/misc/ntfy-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ntfy-sh.nix)
