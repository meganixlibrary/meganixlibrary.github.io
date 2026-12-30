---
title: "nix nar"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-nar.html"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Experimental Commands > nix nar"
---

# nix nar

> **Warning:** This program is [**experimental**](../../development/experimental-features.md#nix-command) and its interface is subject to change.

## Name

`nix nar` - create or inspect NAR files

## Synopsis

`nix nar` \[*option*...\] *subcommand*

where *subcommand* is one of the following:

- [`nix nar cat`](nix3-nar-cat.md) - print the contents of a file inside a NAR file on stdout
- [`nix nar dump-path`](nix3-nar-dump-path.md) - serialise a path to stdout in NAR format
- [`nix nar ls`](nix3-nar-ls.md) - show information about a path inside a NAR file
- [`nix nar pack`](nix3-nar-pack.md) - serialise a path to stdout in NAR format

## Description

`nix nar` provides several subcommands for creating and inspecting [*Nix Archives* (NARs)](../../store/file-system-object/content-address.md#nix-archive-nar).

## File format

For the definition of the Nix Archive file format, see [within the protocols chapter](../../protocols/nix-archive/index.md) of the manual.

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
