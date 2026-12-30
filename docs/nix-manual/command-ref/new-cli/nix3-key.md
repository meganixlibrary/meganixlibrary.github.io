---
title: "nix key"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-key.html"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Experimental Commands > nix key"
---

# nix key

> **Warning:** This program is [**experimental**](../../development/experimental-features.md#nix-command) and its interface is subject to change.

## Name

`nix key` - generate and convert Nix signing keys

## Synopsis

`nix key` \[*option*...\] *subcommand*

where *subcommand* is one of the following:

- [`nix key convert-secret-to-public`](nix3-key-convert-secret-to-public.md) - generate a public key for verifying store paths from a secret key read from standard input
- [`nix key generate-secret`](nix3-key-generate-secret.md) - generate a secret key for signing store paths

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
