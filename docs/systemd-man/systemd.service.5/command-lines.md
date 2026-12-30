---
title: "systemd.service(5): Command lines"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#Command%20lines"
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5.md"
---

# systemd.service(5): Command lines

This section describes command line parsing and variable and specifier substitutions for `ExecStart=`, `ExecStartPre=`, `ExecStartPost=`, `ExecReload=`, `ExecStop=`, `ExecStopPost=`, and `ExecCondition=` options.

Multiple command lines may be specified by using the relevant setting multiple times.

Each command line is unquoted using the rules described in "Quoting" section in [systemd.syntax(7)](../systemd.syntax.7.md). The first item becomes the command to execute, and the subsequent items the arguments.

This syntax is inspired by shell syntax, but only the meta-characters and expansions described in the following paragraphs are understood, and the expansion of variables is different. Specifically, redirection using `<`, `<<`, `>`, and `>>`, pipes using `|`, running programs in the background using `&`, and *other elements of shell syntax are not supported*.

The command to execute may contain spaces, but control characters are not allowed.

Each command may be prefixed with a number of special characters:

**Table 2. Special executable prefixes**

| Prefix | Effect |
| --- | --- |
| `@` | If the executable path is prefixed with `@`, the second specified token will be passed as `argv[0]` to the executed process (instead of the actual filename), followed by the further arguments specified, unless `\|` is also specified, in which case it enables login shell semantics for the shell spawned by prefixing `-` to `argv[0]`. |
| `-` | If the executable path is prefixed with `-`, an exit code of the command normally considered a failure (i.e. non-zero exit status or abnormal exit due to signal) is recorded, but has no further effect and is considered equivalent to success. |
| `:` | If the executable path is prefixed with `:`, environment variable substitution (as described below this table) is not applied. |
| `+` | If the executable path is prefixed with `+` then the process is executed with full privileges. In this mode privilege restrictions configured with `User=`, `Group=`, `CapabilityBoundingSet=` or the various file system namespacing options (such as `PrivateDevices=`, `PrivateTmp=`) are not applied to the invoked command line (but still affect any other `ExecStart=`, `ExecStop=`, … lines). Resource limits configured with `LimitCPU=`, `LimitCORE=`, `LimitNOFILE=` and the other resource limit settings described in [systemd.exec(5)](../systemd.exec.5.md) (including the defaults set with `DefaultLimitCPU=`, `DefaultLimitCORE=`, … in [systemd-system.conf(5)](../systemd-system.conf.5.md)) are not applied either, and the invoked command inherits the resource limits of the service manager itself. However, note that this will not bypass options that apply to the whole control group, such as `DevicePolicy=`, see [systemd.resource-control(5)](../systemd.resource-control.5.md) for the full list. |
| `!` | Similar to the `+` character discussed above this permits invoking command lines with elevated privileges. However, unlike `+` the `!` character exclusively alters the effect of `User=`, `Group=` and `SupplementaryGroups=`, i.e. only the stanzas that affect user and group credentials. Note that this setting may be combined with `DynamicUser=`, in which case a dynamic user/group pair is allocated before the command is invoked, but credential changing is left to the executed process itself. |
| `\|` | If `\|` is specified standalone as executable path, invoke the default shell of `User=`. If specified as a prefix, use the shell (`-c`) to spawn the executable. When `@` is used in conjunction, `argv[0]` of shell will be prefixed with `-` to enable login shell semantics. |

`@`, `|`, `-`, `:`, and one of `+`/`!` may be used together and they can appear in any order. However, `+` and `!` may not be specified at the same time.

For each command, the first argument must be either an absolute path to an executable or a simple file name without any slashes. If the command is not a full (absolute) path, it will be resolved to a full path using a fixed search path determined at compilation time. Searched directories include `/usr/local/bin/`, `/usr/bin/`, and their `sbin/` counterparts (only on systems using split `bin/` and `sbin/`). It is thus safe to use just the executable name in case of executables located in any of the "standard" directories, and an absolute path must be used in other cases. Hint: this search path may be queried using `systemd-path search-binaries-default`.

The command line accepts `%` specifiers as described in [systemd.unit(5)](../systemd.unit.5.md).

An argument solely consisting of `;` must be escaped, i.e. specified as `\;`.

Basic environment variable substitution is supported. Use `${FOO}` as part of a word, or as a word of its own, on the command line, in which case it will be erased and replaced by the exact value of the environment variable (if any) including all whitespace it contains, always resulting in exactly a single argument. Use `$FOO` as a separate word on the command line, in which case it will be replaced by the value of the environment variable split at whitespace, resulting in zero or more arguments. For this type of expansion, quotes are respected when splitting into words, and afterwards removed.

Example:

```
Environment="ONE=one" 'TWO=two two'
ExecStart=echo $ONE $TWO ${TWO}
```

This will execute `/bin/echo` with four arguments: `one`, `two`, `two`, and `two two`.

Example:

```
Environment=ONE='one' "TWO='two two' too" THREE=
ExecStart=/bin/echo ${ONE} ${TWO} ${THREE}
ExecStart=/bin/echo $ONE $TWO $THREE
```

This results in `/bin/echo` being called twice, the first time with arguments `one`, `'two two' too`, , and the second time with arguments `one`, `two two`, `too`.

Unless for commands with the special executable prefix `:`, to pass a literal dollar sign, use `$$`. Variables whose value is not known at expansion time are treated as empty strings. Note that the first argument (i.e. the program to execute) may not be a variable.

Variables to be used in this fashion may be defined through `Environment=` and `EnvironmentFile=`. In addition, variables listed in the section "Environment variables in spawned processes" in [systemd.exec(5)](../systemd.exec.5.md), which are considered "static configuration", may be used (this includes e.g. `$USER`, but not `$TERM`).

Note that shell command lines are not directly supported, and `|` invokes the user's default shell which isn't deterministic. It's recommended to specify a shell implementation explicitly if portability is desired. Example:

```
ExecStart=sh -c 'dmesg | tac'
```

Example:

```
ExecStart=echo one
ExecStart=echo "two two"
```

This will execute `echo` two times, each time with one argument: `one` and `two two`, respectively. Because two commands are specified, `Type=oneshot` must be used.

Example:

```
Type=oneshot
ExecStart=:echo $USER
ExecStart=-false
ExecStart=+:@true $TEST
```

This will execute `/usr/bin/echo` with the literal argument `$USER` (`:` suppresses variable expansion), and then `/usr/bin/false` (the return value will be ignored because `-` suppresses checking of the return value), and `/usr/bin/true` (with elevated privileges, with `$TEST` as `argv[0]`).

Example:

```
ExecStart=echo / >/dev/null & \; \
ls
```

This will execute `echo` with five arguments: `/`, `>/dev/null`, `&`, `;`, and `ls`.
