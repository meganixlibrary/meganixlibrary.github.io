---
title: "services.transfer-sh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.transfer-sh"
license: "MIT"
options: 5
---

# services.transfer-sh

## `services.transfer-sh.enable`

Whether to enable Easy and fast file sharing from the command-line.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/transfer-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/transfer-sh.nix)

## `services.transfer-sh.package`

The transfer-sh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.transfer-sh
```

**Declared in:** [nixos/modules/services/misc/transfer-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/transfer-sh.nix)

## `services.transfer-sh.provider`

Storage providers to use

**Type:** `one of "local", "s3", "storj", "gdrive"`

**Default:**

```nix
"local"
```

**Declared in:** [nixos/modules/services/misc/transfer-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/transfer-sh.nix)

## `services.transfer-sh.secretFile`

Path to file containing environment variables. Useful for passing down secrets. Some variables that can be considered secrets are:

- AWS_ACCESS_KEY
- AWS_ACCESS_KEY
- TLS_PRIVATE_KEY
- HTTP_AUTH_HTPASSWD

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/transfer-sh.env"
```

**Declared in:** [nixos/modules/services/misc/transfer-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/transfer-sh.nix)

## `services.transfer-sh.settings`

Additional configuration for transfer-sh, see <https://github.com/dutchcoders/transfer.sh#usage-1> for supported values.

For secrets use secretFile option instead.

**Type:** `open submodule of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  BASEDIR = "/var/lib/transfer.sh";
  LISTENER = ":8080";
  TLS_LISTENER_ONLY = false;
}
```

**Declared in:** [nixos/modules/services/misc/transfer-sh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/transfer-sh.nix)
