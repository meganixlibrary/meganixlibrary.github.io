---
title: "services.opensmtpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opensmtpd"
license: "MIT"
options: 6
---

# services.opensmtpd

## `services.opensmtpd.enable`

Whether to enable the OpenSMTPD server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/opensmtpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opensmtpd.nix)

## `services.opensmtpd.package`

The opensmtpd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opensmtpd
```

**Declared in:** [nixos/modules/services/mail/opensmtpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opensmtpd.nix)

## `services.opensmtpd.extraServerArgs`

Extra command line arguments provided when the smtpd process is started.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-v"
  "-P mta"
]
```

**Declared in:** [nixos/modules/services/mail/opensmtpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opensmtpd.nix)

## `services.opensmtpd.procPackages`

Packages to search for filters, tables, queues, and schedulers.

Add packages here if you want to use them as as such, for example from the opensmtpd-table-\* packages.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/opensmtpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opensmtpd.nix)

## `services.opensmtpd.serverConfiguration`

The contents of the smtpd.conf configuration file. See the OpenSMTPD documentation for syntax information.

**Type:** `strings concatenated with "\n"`

**Example:**

```nix
''
  listen on lo
  accept for any deliver to lmtp localhost:24
''
```

**Declared in:** [nixos/modules/services/mail/opensmtpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opensmtpd.nix)

## `services.opensmtpd.setSendmail`

Whether to set the system sendmail to OpenSMTPD's.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/opensmtpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opensmtpd.nix)
