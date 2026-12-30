---
title: "services.syslog-ng"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.syslog-ng"
license: "MIT"
options: 5
---

# services.syslog-ng

## `services.syslog-ng.enable`

Whether to enable the syslog-ng daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/logging/syslog-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslog-ng.nix)

## `services.syslog-ng.package`

The syslogng package to use.

**Type:** `package`

**Default:**

```nix
pkgs.syslogng
```

**Declared in:** [nixos/modules/services/logging/syslog-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslog-ng.nix)

## `services.syslog-ng.configHeader`

The very first lines of the configuration file. Should usually contain the syslog-ng version header.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  @version: 4.4
  @include "scl.conf"
''
```

**Declared in:** [nixos/modules/services/logging/syslog-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslog-ng.nix)

## `services.syslog-ng.extraConfig`

Configuration added to the end of `syslog-ng.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/logging/syslog-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslog-ng.nix)

## `services.syslog-ng.extraModulePaths`

A list of paths that should be included in syslog-ng's `--module-path` option. They should usually end in `/lib/syslog-ng`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/logging/syslog-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/syslog-ng.nix)
