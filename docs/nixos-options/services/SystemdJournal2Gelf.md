---
title: "services.SystemdJournal2Gelf"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.SystemdJournal2Gelf"
license: "MIT"
options: 4
---

# services.SystemdJournal2Gelf

## `services.SystemdJournal2Gelf.enable`

Whether to enable SystemdJournal2Gelf.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/logging/SystemdJournal2Gelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/SystemdJournal2Gelf.nix)

## `services.SystemdJournal2Gelf.package`

The systemd-journal2gelf package to use.

**Type:** `package`

**Default:**

```nix
pkgs.systemd-journal2gelf
```

**Declared in:** [nixos/modules/services/logging/SystemdJournal2Gelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/SystemdJournal2Gelf.nix)

## `services.SystemdJournal2Gelf.extraOptions`

Any extra flags to pass to SystemdJournal2Gelf. Note that these are basically `journalctl` flags.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/logging/SystemdJournal2Gelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/SystemdJournal2Gelf.nix)

## `services.SystemdJournal2Gelf.graylogServer`

Host and port of your graylog2 input. This should be a GELF UDP input.

**Type:** `string`

**Example:**

```nix
"graylog2.example.com:11201"
```

**Declared in:** [nixos/modules/services/logging/SystemdJournal2Gelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/SystemdJournal2Gelf.nix)
