---
title: "nix registry list"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-registry-list.html"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Experimental Commands > nix registry list"
---

# nix registry list

> **Warning:** This program is [**experimental**](../../development/experimental-features.md#nix-command) and its interface is subject to change.

## Name

`nix registry list` - list available Nix flakes

## Synopsis

`nix registry list` \[*option*...\]

## Examples

- Show the contents of all registries:

  ```console
  # nix registry list
  user   flake:dwarffs github:edolstra/dwarffs/d181d714fd36eb06f4992a1997cd5601e26db8f5
  system flake:nixpkgs path:/nix/store/jschy88crdk7jqqbk1p2b4l1c9gljl9b-source?lastModified=1605220118&narHash=sha256-Und10ixH1WuW0XHYMxxuHRohKYb45R%2fT8CwZuLd2D2Q=&rev=3090c65041104931adda7625d37fa874b2b5c124
  global flake:blender-bin github:edolstra/nix-warez?dir=blender
  global flake:dwarffs github:edolstra/dwarffs
  …
  ```

## Description

This command displays the contents of all registries on standard output. Each line represents one registry entry in the format *type* *from* *to*, where *type* denotes the registry containing the entry:

- `flags`: entries specified on the command line using `--override-flake`.
- `user`: the user registry.
- `system`: the system registry.
- `global`: the global registry.

See the [`nix registry` manual page](nix3-registry.md) for more details.

## Options

### Logging-related options

#### `--debug`

Set the logging verbosity level to 'debug'.

#### `--log-format` *format*

Set the format of log output; one of `raw`, `internal-json`, `bar` or `bar-with-logs`.

#### `--print-build-logs` / `-L`

Print full build logs on standard error.

#### `--quiet`

Decrease the logging verbosity level.

#### `--verbose` / `-v`

Increase the logging verbosity level.

### Miscellaneous global options

#### `--help`

Show usage information.

#### `--offline`

Disable substituters and consider all previously downloaded files up-to-date.

#### `--option` *name* *value*

Set the Nix configuration setting *name* to *value* (overriding `nix.conf`).

#### `--refresh`

Consider all previously downloaded files out-of-date.

#### `--version`

Show version information.

------------------------------------------------------------------------

> **Note:** See [`man nix.conf`](../conf-file/description.md#command-line-flags) for overriding configuration settings with command line flags.
