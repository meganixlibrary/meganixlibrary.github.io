---
title: "services.certspotter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.certspotter"
license: "MIT"
options: 8
---

# services.certspotter

## `services.certspotter.enable`

Whether to enable Cert Spotter, a Certificate Transparency log monitor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/certspotter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/certspotter.nix)

## `services.certspotter.package`

The certspotter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.certspotter
```

**Declared in:** [nixos/modules/services/monitoring/certspotter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/certspotter.nix)

## `services.certspotter.emailRecipients`

A list of email addresses to send certificate updates to.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/certspotter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/certspotter.nix)

## `services.certspotter.extraFlags`

Extra command-line arguments to pass to Cert Spotter

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-no_save"
]
```

**Declared in:** [nixos/modules/services/monitoring/certspotter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/certspotter.nix)

## `services.certspotter.hooks`

Scripts to run upon the detection of a new certificate. See `man 8 certspotter-script` or [the GitHub page](https://github.com/SSLMate/certspotter/blob/master/man/certspotter-script.md) for more info.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  (pkgs.writeShellScript "certspotter-hook" ''
    echo "Event summary: $SUMMARY."
  '')
]
```

**Declared in:** [nixos/modules/services/monitoring/certspotter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/certspotter.nix)

## `services.certspotter.sendmailPath`

Path to the `sendmail` binary. By default, the local sendmail wrapper is used (see `services.mail.sendmailSetuidWrapper`}).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.system-sendmail}/bin/sendmail"
```

**Declared in:** [nixos/modules/services/monitoring/certspotter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/certspotter.nix)

## `services.certspotter.startAtEnd`

Whether to skip certificates issued before the first launch of Cert Spotter. Setting this to `false` will cause Cert Spotter to download tens of terabytes of data.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/certspotter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/certspotter.nix)

## `services.certspotter.watchlist`

Domain names to watch. To monitor a domain with all subdomains, prefix its name with `.` (e.g. `.example.org`).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  ".example.org"
  "another.example.com"
]
```

**Declared in:** [nixos/modules/services/monitoring/certspotter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/certspotter.nix)
