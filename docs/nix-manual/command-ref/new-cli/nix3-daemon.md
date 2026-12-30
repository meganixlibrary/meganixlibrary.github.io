---
title: "nix daemon"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-daemon.html"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Experimental Commands > nix daemon"
---

# nix daemon

> **Warning:** This program is [**experimental**](../../development/experimental-features.md#nix-command) and its interface is subject to change.

## Name

`nix daemon` - daemon to perform store operations on behalf of non-root clients

## Synopsis

`nix daemon` \[*option*...\]

## Examples

- Run the daemon:

  ```console
  # nix daemon
  ```

- Run the daemon and listen on standard I/O instead of binding to a UNIX socket:

  ```console
  # nix daemon --stdio
  ```

- Run the daemon and force all connections to be trusted:

  ```console
  # nix daemon --force-trusted
  ```

- Run the daemon and force all connections to be untrusted:

  ```console
  # nix daemon --force-untrusted
  ```

- Run the daemon, listen on standard I/O, and force all connections to use Nix's default trust:

  ```console
  # nix daemon --stdio --default-trust
  ```

## Description

This command runs the Nix daemon, which is a required component in multi-user Nix installations. It runs build tasks and other operations on the Nix store on behalf of non-root users. Usually you don't run the daemon directly; instead it's managed by a service management framework such as `systemd` on Linux, or `launchctl` on Darwin.

Note that this daemon does not fork into the background.

## Socket path

Unless `--stdio` is used, the daemon listens on a Unix domain socket. The socket path is determined similarly as for the [Local Daemon Store](../../store/types/local-daemon-store.md):

1.  The `--socket-path` flag, if passed.

2.  The [`NIX_DAEMON_SOCKET_PATH`](../env-common.md#nix_daemon_socket_path) environment variable, if set.

3.  Otherwise, `daemon-socket/socket` within the store's state directory. The [Local Store](../../store/types/local-store.md), [Local Daemon Store](../../store/types/local-daemon-store.md), and [Experimental SSH Store with filesystem mounted](../../store/types/experimental-ssh-store-with-filesystem-mounted.md) each have their own per-store state directory. For other store types, the global [`NIX_STATE_DIR`](../env-common.md#nix_state_dir) is used.

## Systemd socket activation

`nix daemon` supports systemd socket-based activation using the `nix-daemon.socket` unit in the Nix distribution. It supports listening on multiple addresses; for example, the following stanza in `nix-daemon.socket` makes the daemon listen on two Unix domain sockets:

```
[Socket]
ListenStream=/nix/var/nix/daemon-socket/socket
ListenStream=/nix/var/nix/daemon-socket/socket-2
```

## Options

### `--default-trust`

Use Nix's default trust.

### `--force-trusted`

Force the daemon to trust connecting clients.

### `--force-untrusted`

Force the daemon to not trust connecting clients. The connection is processed by the receiving daemon before forwarding commands.

### `--process-ops`

Forces the daemon to process received commands itself rather than forwarding the commands straight to the remote store.

```
        This is useful for the `mounted-ssh://` store where some actions need to be performed on the remote end but as connected user, and not as the user of the underlying daemon on the remote end.
```

### `--socket-path` *path*

Path to the daemon's UNIX socket. Overrides `NIX_DAEMON_SOCKET_PATH` and the default. Incompatible with `--stdio`.

### `--stdio`

Attach to standard I/O, instead of using UNIX socket(s).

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
