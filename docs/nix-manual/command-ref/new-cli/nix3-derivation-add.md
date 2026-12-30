---
title: "nix derivation add"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-derivation-add.html"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Experimental Commands > nix derivation add"
---

# nix derivation add

> **Warning:** This program is [**experimental**](../../development/experimental-features.md#nix-command) and its interface is subject to change.

## Name

`nix derivation add` - add a store derivation

## Synopsis

`nix derivation add` \[*option*...\]

## Description

This command reads from standard input a JSON representation of a [store derivation](../../glossary.md#store-derivation).

Store derivations are used internally by Nix. They are store paths with extension `.drv` that represent the build-time dependency graph to which a Nix expression evaluates.

`nix derivation add` takes a single derivation in the JSON format. See [the manual](../../protocols/json/derivation/index.md) for a documentation of this format.

## Options

### `--dry-run`

Show what this command would do without doing it.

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
