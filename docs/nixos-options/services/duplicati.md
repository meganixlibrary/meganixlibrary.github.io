---
title: "services.duplicati"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.duplicati"
license: "MIT"
options: 8
---

# services.duplicati

## `services.duplicati.enable`

Whether to enable Duplicati.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/duplicati.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicati.nix)

## `services.duplicati.package`

The duplicati package to use.

**Type:** `package`

**Default:**

```nix
pkgs.duplicati
```

**Declared in:** [nixos/modules/services/backup/duplicati.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicati.nix)

## `services.duplicati.dataDir`

The directory where Duplicati stores its data files.

> **Note:** If left as the default value this directory will automatically be created before the Duplicati server starts, otherwise you are responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `string`

**Default:**

```nix
"/var/lib/duplicati"
```

**Declared in:** [nixos/modules/services/backup/duplicati.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicati.nix)

## `services.duplicati.interface`

Listening interface for the web UI Set it to "any" to listen on all available interfaces

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/backup/duplicati.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicati.nix)

## `services.duplicati.parameters`

This option can be used to store some or all of the options given to the commandline client. Each line in this option should be of the format --option=value. The options in this file take precedence over the options provided through command line arguments. [Duplicati docs: parameters-file](https://duplicati.readthedocs.io/en/latest/06-advanced-options/#parameters-file)

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  --webservice-allowedhostnames=*
''
```

**Declared in:** [nixos/modules/services/backup/duplicati.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicati.nix)

## `services.duplicati.parametersFile`

This file can be used to store some or all of the options given to the commandline client. Each line in the file option should be of the format --option=value. The options in this file take precedence over the options provided through command line arguments. [Duplicati docs: parameters-file](https://duplicati.readthedocs.io/en/latest/06-advanced-options/#parameters-file)

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/duplicati.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicati.nix)

## `services.duplicati.port`

Port serving the web interface

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8200
```

**Declared in:** [nixos/modules/services/backup/duplicati.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicati.nix)

## `services.duplicati.user`

Duplicati runs as it's own user. It will only be able to backup world-readable files. Run as root with special care.

**Type:** `string`

**Default:**

```nix
"duplicati"
```

**Declared in:** [nixos/modules/services/backup/duplicati.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicati.nix)
