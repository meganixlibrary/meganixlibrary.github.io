---
title: "services.infinoted"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.infinoted"
license: "MIT"
options: 13
---

# services.infinoted

## `services.infinoted.enable`

Whether to enable infinoted.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.package`

The libinfinity package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libinfinity
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.certificateChain`

Chain of CA-certificates to which our `certificateFile` is relative. Optional for TLS.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.certificateFile`

Server certificate to use for TLS

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.extraConfig`

Additional configuration to append to infinoted.conf

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  [autosave]
  interval=10
''
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.group`

What to call the primary group of the dedicated user under which infinoted is run

**Type:** `string`

**Default:**

```nix
"infinoted"
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.keyFile`

Private key to use for TLS

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.passwordFile`

File to read server-wide password from

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.plugins`

Plugins to enable

**Type:** `list of string`

**Default:**

```nix
[
  "note-text"
  "note-chat"
  "logging"
  "autosave"
]
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.port`

Port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6523
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.rootDirectory`

Root of the directory structure to serve

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/infinoted/documents/"
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.securityPolicy`

How strictly to enforce clients connection with TLS.

**Type:** `one of "no-tls", "allow-tls", "require-tls"`

**Default:**

```nix
"require-tls"
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)

## `services.infinoted.user`

What to call the dedicated user under which infinoted is run

**Type:** `string`

**Default:**

```nix
"infinoted"
```

**Declared in:** [nixos/modules/services/editors/infinoted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/editors/infinoted.nix)
