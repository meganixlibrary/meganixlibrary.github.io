---
title: "security.agnos"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.agnos"
license: "MIT"
options: 19
---

# security.agnos

## `security.agnos.enable`

Whether to enable agnos.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.generateKeys.enable`

Enable automatic generation of account keys.

When this is `true`, a key will be generated for each account where the file referred to by the `private_key` path does not exist yet.

Currently, only RSA keys can be generated.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.generateKeys.keySize`

Key size in bits to use when generating new keys.

**Type:** `signed integer`

**Default:**

```nix
4096
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.group`

Group to run Agnos as. The acquired certificates will be owned by this group.

**Type:** `string`

**Default:**

```nix
"agnos"
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.persistent`

When `true`, use a persistent systemd timer.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.server`

ACME Directory Resource URI. Defaults to Let's Encrypt's production endpoint, `https://acme-v02.api.letsencrypt.org/directory`, if unset.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.serverCa`

The root certificate (in PEM format) of the ACME server's HTTPS interface.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.settings`

Settings

**Type:** `open submodule of attribute set of (TOML value)`

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.settings.accounts`

A list of ACME accounts. Each account is associated with an email address and can be used to obtain an arbitrary amount of certificate (subject to provider's rate limits, see e.g. [Let's Encrypt Rate Limits](https://letsencrypt.org/docs/rate-limits/)).

**Type:** `list of (open submodule of attribute set of (TOML value))`

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.settings.accounts.*.certificates`

Certificates for agnos to issue or renew.

**Type:** `list of (open submodule of attribute set of (TOML value))`

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.settings.accounts.*.certificates.*.domains`

Domains the certificate represents

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
["a.example.com", "b.example.com", "*b.example.com"]
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.settings.accounts.*.certificates.*.fullchain_output_file`

Output path for the full chain including the acquired certificate. If a relative path is specified, the file will be created in `/var/lib/agnos`.

**Type:** `string`

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.settings.accounts.*.certificates.*.key_output_file`

Output path for the certificate private key. If a relative path is specified, the file will be created in `/var/lib/agnos`.

**Type:** `string`

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.settings.accounts.*.email`

Email associated with this account.

**Type:** `string`

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.settings.accounts.*.private_key_path`

Path of the PEM-encoded private key for this account. Currently, only RSA keys are supported.

If this path does not exist, then the behavior depends on `generateKeys.enable`. When this option is `true`, the key will be automatically generated and saved to this path. When it is `false`, agnos will fail.

If a relative path is specified, the key will be looked up (or generated and saved to) under `/var/lib/agnos`.

**Type:** `string`

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.settings.dns_listen_addr`

Address for agnos to listen on. Note that this needs to be reachable by the outside world, and 53 is required in most situations since `NS` records do not allow specifying the port.

**Type:** `string`

**Default:**

```nix
"0.0.0.0:53"
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.startAt`

How often or when to run agnos.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string or list of string`

**Default:**

```nix
"daily"
```

**Example:**

```nix
"02:00"
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.temporarilyOpenFirewall`

When `true`, will open the port specified in `settings.dns_listen_addr` before running the agnos service, and close it when agnos finishes running.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)

## `security.agnos.user`

User to run Agnos as. The acquired certificates will be owned by this user.

**Type:** `string`

**Default:**

```nix
"agnos"
```

**Declared in:** [nixos/modules/security/agnos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/agnos.nix)
