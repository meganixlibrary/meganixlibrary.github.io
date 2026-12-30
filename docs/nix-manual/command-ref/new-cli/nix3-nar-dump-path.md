---
title: "nix nar dump-path"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-nar-dump-path.html"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Experimental Commands > nix nar dump-path"
---

# nix nar dump-path

> **Warning:** This program is [**experimental**](../../development/experimental-features.md#nix-command) and its interface is subject to change.

## Name

`nix nar dump-path` - serialise a path to stdout in NAR format

## Synopsis

`nix nar dump-path` \[*option*...\] *path*

## Examples

- To serialise directory `foo` as a [Nix Archive (NAR)](../../store/file-system-object/content-address.md#nix-archive-nar):

  ```console
  # nix nar pack ./foo > foo.nar
  ```

## Description

This command generates a [Nix Archive (NAR)](../../store/file-system-object/content-address.md#nix-archive-nar) file containing the serialisation of *path*, which must contain only regular files, directories and symbolic links. The NAR is written to standard output.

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
