---
title: "nix store add"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-store-add.html"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Experimental Commands > nix store add"
---

# nix store add

> **Warning:** This program is [**experimental**](../../development/experimental-features.md#nix-command) and its interface is subject to change.

## Name

`nix store add` - add a file or directory to the Nix store

## Synopsis

`nix store add` \[*option*...\] *path*

## Description

Copy *path* to the Nix store, and print the resulting store path on standard output.

> **Warning:** The resulting store path is not registered as a garbage collector root, so it could be deleted before you have a chance to register it.

## Examples

Add a directory to the store:

```console
# mkdir dir
# echo foo > dir/bar

# nix store add ./dir
/nix/store/6pmjx56pm94n66n4qw1nff0y1crm8nqg-dir

# cat /nix/store/6pmjx56pm94n66n4qw1nff0y1crm8nqg-dir/bar
foo
```

## Options

### `--dry-run`

Show what this command would do without doing it.

### `--hash-algo` *hash-algo*

Hash algorithm (`blake3`, `md5`, `sha1`, `sha256`, or `sha512`).

### `--mode` *content-address-method*

How to compute the content-address of the store object. One of:

- [`nar`](../../store/store-object/content-address.md#nix-archive) (the default): Serialises the input as a [Nix Archive](../../store/file-system-object/content-address.md#nix-archive-nar) and passes that to the hash function.

- [`flat`](../../store/store-object/content-address.md#flat): Assumes that the input is a single file and [directly passes](../../store/file-system-object/content-address.md#flat) it to the hash function.

- [`text`](../../store/store-object/content-address.md#text): Like `flat`, but used for [derivations](../../glossary.md#store-derivation) serialized in store object and [`builtins.toFile`](../../language/builtins/tofile-name-s.md). For advanced use-cases only; for regular usage prefer `nar` and `flat`.

### `--name` / `-n` *name*

Override the name component of the store path. It defaults to the base name of *path*.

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
