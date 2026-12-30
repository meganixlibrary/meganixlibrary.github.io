---
title: "nix nar ls"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-nar-ls.html"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Experimental Commands > nix nar ls"
---

# nix nar ls

> **Warning:** This program is [**experimental**](../../development/experimental-features.md#nix-command) and its interface is subject to change.

## Name

`nix nar ls` - show information about a path inside a NAR file

## Synopsis

`nix nar ls` \[*option*...\] *nar* *path*

## Examples

- To list a specific file in a [NAR](../../store/file-system-object/content-address.md#nix-archive-nar):

  ```console
  # nix nar ls --long ./hello.nar /bin/hello
  -r-xr-xr-x                38184 hello
  ```

- To recursively list the contents of a directory inside a NAR, in JSON format:

  ```console
  # nix nar ls --json --recursive ./hello.nar /bin
  {"type":"directory","entries":{"hello":{"type":"regular","size":38184,"executable":true,"narOffset":400}}}
  ```

## Description

This command shows information about a *path* inside [Nix Archive (NAR)](../../store/file-system-object/content-address.md#nix-archive-nar) file *nar*.

## Options

### `--directory` / `-d`

Show directories rather than their contents.

### `--json`

Produce output in JSON format, suitable for consumption by another program.

### `--long` / `-l`

Show detailed file information.

### `--no-pretty`

Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines.

```
              See `--pretty`.
```

### `--pretty`

Print multi-line, indented JSON output for readability.

```
              Default: indent if output is to a terminal.

              This option is only effective when `--json` is also specified.
```

### `--recursive` / `-R`

List subdirectories recursively.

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
