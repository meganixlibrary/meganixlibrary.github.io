---
title: "Local Daemon Store"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/store/types/local-daemon-store.html"
license: "LGPL-2.1-or-later"
nav: "Nix Store > Store Types > Local Daemon Store"
---

# Local Daemon Store

**Store URL format**: `daemon`, `unix://`*path*

This store type accesses a Nix store by talking to a Nix daemon listening on the Unix domain socket *path*.

When *path* is not specified (i.e. the `daemon` pseudo-URL or bare `unix://`), the socket path is determined as follows:

1.  The [`NIX_DAEMON_SOCKET_PATH`](../../command-ref/env-common.md#nix_daemon_socket_path) environment variable, if set.

2.  Otherwise, `daemon-socket/socket` within the [`state`](#state) directory.

## Settings

### `log`

Directory where Nix stores log files.

Defaults to [`NIX_LOG_DIR`](../../command-ref/env-common.md#nix_log_dir) when [`root`](#root) is not set.

**Default:** `/nix/var/log/nix`

### `max-connection-age`

Maximum age of a connection before it is closed.

**Default:** `4294967295`

### `max-connections`

Maximum number of concurrent connections to the Nix daemon.

**Default:** `1`

### `path-info-cache-size`

Size of the in-memory store path metadata cache.

**Default:** `65536`

### `priority`

Priority of this store when used as a [substituter](../../command-ref/conf-file/available-settings/substituters.md). A lower value means a higher priority.

**Default:** `0`

### `real`

Physical path of the Nix store.

Defaults to [`store`](#store) when [`root`](#root) is not set.

**Default:** `/nix/store`

### `root`

Directory prefixed to all other paths.

**Default:** \`\`

### `state`

Directory where Nix stores state.

Defaults to [`NIX_STATE_DIR`](../../command-ref/env-common.md#nix_state_dir) when [`root`](#root) is not set.

**Default:** `/dummy`

### `store`

Logical location of the Nix store, usually `/nix/store`.

Defaults to [`NIX_STORE_DIR`](../../command-ref/env-common.md#nix_store_dir) if unset.

Note that you can only copy store paths between stores if they have the same `store` setting.

**Default:** `/nix/store`

### `system-features`

Optional [system features](../../command-ref/conf-file/available-settings/system-features.md) available on the system this store uses to build derivations.

Example: `"kvm"`

**Default:** *machine-specific*

### `trusted`

Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the [`trusted-public-keys`](../../command-ref/conf-file/available-settings/trusted-public-keys.md) setting.

**Default:** `false`

### `want-mass-query`

Whether this store can be queried efficiently for path validity when used as a [substituter](../../command-ref/conf-file/available-settings/substituters.md).

**Default:** `false`
