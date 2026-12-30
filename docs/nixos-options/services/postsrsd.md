---
title: "services.postsrsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.postsrsd"
license: "MIT"
options: 15
---

# services.postsrsd

## `services.postsrsd.enable`

Whether to enable the postsrsd SRS server for Postfix..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.package`

The postsrsd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.postsrsd
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.configurePostfix`

Whether and how to integrate postsrsd into the local Postfix instance.

> **Caution:** Boolean values are deprecated and retained for backwards compatibility. `true` is equivalent to `socketmap`, and `false` is equivalent to `none`.

**Type:** `one of true, false, "none", "socketmap", "milter"`

**Default:**

```nix
"socketmap"
```

**Example:**

```nix
"milter"
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.group`

Group for the daemon

**Type:** `string`

**Default:**

```nix
"postsrsd"
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.secretsFile`

Secret keys used for signing and verification.

> **Note:** The secret will be generated, if it does not exist at the given path.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/postsrsd/postsrsd.secret"
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.settings`

Configuration options for the postsrsd.conf file.

See the [example configuration](https://github.com/roehling/postsrsd/blob/2.4.2/doc/postsrsd.conf) for possible values.

**Type:** `open submodule of attribute set of (boolean or floating point number or signed integer or absolute path or string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.settings.chroot-dir`

Path to chroot into at runtime as an additional layer of protection.

> **Note:** We confine the runtime environment through systemd hardening instead, so this option is read-only.

**Type:** `string` (read only)

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.settings.domains`

List of local domains, that do not require rewriting.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "example.com"
]
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.settings.milter`

Milter listener configuration in `unix:/path/to/socket` or `inet:host:port` format.

**Type:** `null or string matching the pattern ^(unix|inet):.+`

**Default:**

```nix
"unix:/run/postsrsd/milter"
```

**Example:**

```nix
"inet:localhost:9997"
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.settings.secrets-file`

Path to the file containing the secret keys.

> **Note:** Secrets are passed using `LoadCredential=` on the systemd unit, so this options is read-only.
>
> Configure [`services.postsrsd.secretsFile`](#servicespostsrsdsecretsfile) instead.

**Type:** `string` (read only)

**Default:**

```nix
"\${CREDENTIALS_DIRECTORY}/secrets-file"
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.settings.separator`

SRS tag separator used in generated sender addresses.

Unless you have a very good reason, you should leave this setting at its default.

**Type:** `one of "-", "=", "+"`

**Default:**

```nix
"="
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.settings.socketmap`

Socketmap listener configuration in `unix:/path/to/socket` or `inet:host:port` format.

**Type:** `null or string matching the pattern ^(unix|inet):.+`

**Default:**

```nix
"unix:/run/postsrsd/socketmap"
```

**Example:**

```nix
"inet:localhost:10003"
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.settings.srs-domain`

Dedicated mail domain used for ephemeral SRS envelope addresses.

Recommended to configure, when hosting multiple unrelated mail domains (e.g. for different customers), to prevent privacy issues.

Set to `null` to not configure any `srs-domain`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"srs.example.com"
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.settings.unprivileged-user`

Unprivileged user to drop privileges to.

> **Note:** Our systemd unit never runs postsrsd as a privileged process, so this option is read-only.

**Type:** `string` (read only)

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)

## `services.postsrsd.user`

User for the daemon

**Type:** `string`

**Default:**

```nix
"postsrsd"
```

**Declared in:** [nixos/modules/services/mail/postsrsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postsrsd.nix)
