---
title: "systemd.exec(5): Sandboxing: RuntimeDirectory=, StateDirectory=, CacheDirectory=, LogsDirectory=, ConfigurationDirectory="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#RuntimeDirectory="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: RuntimeDirectory=, StateDirectory=, CacheDirectory=, LogsDirectory=, ConfigurationDirectory=

These options take a whitespace-separated list of directory names. The specified directory names must be relative, and may not include `..`. If set, when the unit is started, one or more directories by the specified names will be created (including their parents) below the locations defined in the following table. Also, the corresponding environment variable will be defined with the full paths of the directories. If multiple directories are set, then in the environment variable the paths are concatenated with colon (`:`).

If `DynamicUser=` is used, and if the kernel version supports [id-mapped mounts](https://lwn.net/Articles/896255/), the specified directories will be owned by "nobody" in the host namespace and will be mapped to (and will be owned by) the service's UID/GID in its own namespace. For backward compatibility, existing directories created without id-mapped mounts will be kept untouched.

**Table 2. Automatic directory creation and environment variables**

| Directory | Below path for system units | Below path for user units | Environment variable set |
| --- | --- | --- | --- |
| `RuntimeDirectory=` | `/run/` | `$XDG_RUNTIME_DIR` | `$RUNTIME_DIRECTORY` |
| `StateDirectory=` | `/var/lib/` | `$XDG_STATE_HOME` | `$STATE_DIRECTORY` |
| `CacheDirectory=` | `/var/cache/` | `$XDG_CACHE_HOME` | `$CACHE_DIRECTORY` |
| `LogsDirectory=` | `/var/log/` | `$XDG_STATE_HOME``/log/` | `$LOGS_DIRECTORY` |
| `ConfigurationDirectory=` | `/etc/` | `$XDG_CONFIG_HOME` | `$CONFIGURATION_DIRECTORY` |

In case of `RuntimeDirectory=` the innermost subdirectories are removed when the unit is stopped. It is possible to preserve the specified directories in this case if `RuntimeDirectoryPreserve=` is configured to `restart` or `yes` (see below). The directories specified with `StateDirectory=`, `CacheDirectory=`, `LogsDirectory=`, `ConfigurationDirectory=` are not removed when the unit is stopped.

Except in case of `ConfigurationDirectory=`, the innermost specified directories will be owned by the user and group specified in `User=` and `Group=`. If the specified directories already exist and their owning user or group do not match the configured ones, all files and directories below the specified directories as well as the directories themselves will have their file ownership recursively changed to match what is configured. As an optimization, if the specified directories are already owned by the right user and group, files and directories below of them are left as-is, even if they do not match what is requested. The innermost specified directories will have their access mode adjusted to the what is specified in `RuntimeDirectoryMode=`, `StateDirectoryMode=`, `CacheDirectoryMode=`, `LogsDirectoryMode=` and `ConfigurationDirectoryMode=`.

These options imply `BindPaths=` for the specified paths. When combined with `RootDirectory=` or `RootImage=` these paths always reside on the host and are mounted from there into the unit's file system namespace.

If `DynamicUser=` is used, the logic for `CacheDirectory=`, `LogsDirectory=` and `StateDirectory=` is slightly altered: the directories are created below `/var/cache/private`, `/var/log/private` and `/var/lib/private`, respectively, which are host directories made inaccessible to unprivileged users, which ensures that access to these directories cannot be gained through dynamic user ID recycling. Symbolic links are created to hide this difference in behaviour. Both from perspective of the host and from inside the unit, the relevant directories hence always appear directly below `/var/cache`, `/var/log` and `/var/lib`.

Use `RuntimeDirectory=` to manage one or more runtime directories for the unit and bind their lifetime to the daemon runtime. This is particularly useful for unprivileged daemons that cannot create runtime directories in `/run/` due to lack of privileges, and to make sure the runtime directory is cleaned up automatically after use. For runtime directories that require more complex or different configuration or lifetime guarantees, please consider using [tmpfiles.d(5)](../../tmpfiles.d.5.md).

`RuntimeDirectory=`, `StateDirectory=`, `CacheDirectory=` and `LogsDirectory=` optionally support two more parameters, separated by `:`. The second parameter will be interpreted as a destination path that will be created as a symlink to the directory. The symlinks will be created after any `BindPaths=` or `TemporaryFileSystem=` options have been set up, to make ephemeral symlinking possible. The same source can have multiple symlinks, by using the same first parameter, but a different second parameter. The third parameter is a flags field, and since v257 can take a value of `ro` to make the directory read only for the service. This is also supported for `ConfigurationDirectory=`. If multiple symlinks are set up, the directory will be read only if at least one is configured to be read only. To pass a flag without a destination symlink, the second parameter can be empty, for example:

```
ConfigurationDirectory=foo::ro
```

The directories defined by these options are always created under the standard paths used by systemd (`/var/`, `/run/`, `/etc/`, …). If the service needs directories in a different location, a different mechanism has to be used to create them.

[tmpfiles.d(5)](../../tmpfiles.d.5.md) provides functionality that overlaps with these options. Using these options is recommended, because the lifetime of the directories is tied directly to the lifetime of the unit, and it is not necessary to ensure that the `tmpfiles.d` configuration is executed before the unit is started.

To remove any of the directories created by these settings, use the `systemctl clean …` command on the relevant units, see [systemctl(1)](../../systemctl.1.md) for details.

Example: if a system service unit has the following,

```
RuntimeDirectory=foo/bar baz
```

the service manager creates `/run/foo` (if it does not exist), `/run/foo/bar`, and `/run/baz`. The directories `/run/foo/bar` and `/run/baz` except `/run/foo` are owned by the user and group specified in `User=` and `Group=`, and removed when the service is stopped.

Example: if a system service unit has the following,

```
RuntimeDirectory=foo/bar
StateDirectory=aaa/bbb ccc
```

then the environment variable `RUNTIME_DIRECTORY` is set with `/run/foo/bar`, and `STATE_DIRECTORY` is set with `/var/lib/aaa/bbb:/var/lib/ccc`.

Example: if a system service unit has the following,

```
RuntimeDirectory=foo:bar foo:baz
```

the service manager creates `/run/foo` (if it does not exist), and `/run/bar` plus `/run/baz` as symlinks to `/run/foo`.

Added in version 211.
