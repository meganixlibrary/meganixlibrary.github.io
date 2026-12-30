---
title: "systemd.exec(5): Environment"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#Environment"
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5.md"
---

# systemd.exec(5): Environment

## `Environment=`

Sets environment variables for executed processes. Each line is unquoted using the rules described in "Quoting" section in [systemd.syntax(7)](../systemd.syntax.7.md) and becomes a list of variable assignments. If you need to assign a value containing spaces or the equals sign to a variable, put quotes around the whole assignment. Variable expansion is not performed inside the strings and the `$` character has no special meaning. Specifier expansion is performed, see the "Specifiers" section in [systemd.unit(5)](../systemd.unit.5.md).

This option may be specified more than once, in which case all listed variables will be set. If the same variable is listed twice, the later setting will override the earlier setting. If the empty string is assigned to this option, the list of environment variables is reset, all prior assignments have no effect.

The names of the variables can contain ASCII letters, digits, and the underscore character. Variable names cannot be empty or start with a digit. In variable values, most characters are allowed, but non-printable characters are currently rejected.

Example:

```
Environment="VAR1=word1 word2" VAR2=word3 "VAR3=$word 5 6"
```

gives three variables `VAR1`, `VAR2`, `VAR3` with the values `word1 word2`, `word3`, `$word 5 6`.

See [environ(7)](https://man7.org/linux/man-pages/man7/environ.7.html) for details about environment variables.

Note that environment variables are not suitable for passing secrets (such as passwords, key material, …) to service processes. Environment variables set for a unit are exposed to unprivileged clients via D-Bus IPC, and generally not understood as being data that requires protection. Moreover, environment variables are propagated down the process tree, including across security boundaries (such as setuid/setgid executables), and hence might leak to processes that should not have access to the secret data. Use `LoadCredential=`, `LoadCredentialEncrypted=` or `SetCredentialEncrypted=` (see below) to pass data to unit processes securely.

## `EnvironmentFile=`

Similar to `Environment=`, but reads the environment variables from a text file. The text file should contain newline-separated variable assignments. Empty lines, lines without an `=` separator, or lines starting with `;` or `#` will be ignored, which may be used for commenting. The file must be encoded with UTF-8. Valid characters are [unicode scalar values](https://www.unicode.org/glossary/#unicode_scalar_value) other than [unicode noncharacters](https://www.unicode.org/glossary/#noncharacter), `U+0000` `NUL`, and `U+FEFF` [unicode byte order mark](https://www.unicode.org/glossary/#byte_order_mark). Control codes other than `NUL` are allowed.

In the file, an unquoted value after the `=` is parsed with the same backslash-escape rules as [POSIX shell unquoted text](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html#tag_18_02_01), but unlike in a shell, interior whitespace is preserved and quotes after the first non-whitespace character are preserved. Leading and trailing whitespace (space, tab, carriage return) is discarded, but interior whitespace within the line is preserved verbatim. A line ending with a backslash will be continued to the following one, with the newline itself discarded. A backslash `\` followed by any character other than newline will preserve the following character, so that `\\` will become the value `\`.

In the file, a `'`-quoted value after the `=` can span multiple lines and contain any character verbatim other than single quote, like [POSIX shell single-quoted text](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html#tag_18_02_02). No backslash-escape sequences are recognized. Leading and trailing whitespace outside of the single quotes is discarded.

In the file, a `"`-quoted value after the `=` can span multiple lines, and the same escape sequences are recognized as in [POSIX shell double-quoted text](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html#tag_18_02_03). Backslash (`\`) followed by any of ``"\`$`` will preserve that character. A backslash followed by newline is a line continuation, and the newline itself is discarded. A backslash followed by any other character is ignored; both the backslash and the following character are preserved verbatim. Leading and trailing whitespace outside of the double quotes is discarded.

The argument passed should be an absolute filename or wildcard expression. If the file does not exist, cannot be read, or contains invalid content, the service will fail to start. To make the file optional, prefix the path with `-`, which causes all errors related to the file to be silently ignored. This option may be specified more than once in which case all specified files are read. If the empty string is assigned to this option, the list of files to read is reset, all prior assignments have no effect.

Note that shell variables such as `$HOME` are not expanded in this path. Use `%`-specifiers instead; for example, `%h` expands to the user's home directory.

The files listed with this directive will be read shortly before the process is executed (more specifically, after all processes from a previous unit state terminated. This means you can generate these files in one unit state, and read it with this option in the next. The files are read from the file system of the service manager, before any file system changes like bind mounts take place).

Settings from these files override settings made with `Environment=`. If the same variable is set twice from these files, the files will be read in the order they are specified and the later setting will override the earlier setting.

## `PassEnvironment=`

Pass environment variables set for the system service manager to executed processes. Takes a space-separated list of variable names. This option may be specified more than once, in which case all listed variables will be passed. If the empty string is assigned to this option, the list of environment variables to pass is reset, all prior assignments have no effect. Variables specified that are not set for the system manager will not be passed and will be silently ignored. Note that this option is only relevant for the system service manager, as system services by default do not automatically inherit any environment variables set for the service manager itself. However, in case of the user service manager all environment variables are passed to the executed processes anyway, hence this option is without effect for the user service manager.

Variables set for invoked processes due to this setting are subject to being overridden by those configured with `Environment=` or `EnvironmentFile=`.

Example:

```
PassEnvironment=VAR1 VAR2 VAR3
```

passes three variables `VAR1`, `VAR2`, `VAR3` with the values set for those variables in PID1.

See [environ(7)](https://man7.org/linux/man-pages/man7/environ.7.html) for details about environment variables.

Added in version 228.

## `UnsetEnvironment=`

Explicitly unset environment variable assignments that would normally be passed from the service manager to invoked processes of this unit. Takes a space-separated list of variable names or variable assignments. This option may be specified more than once, in which case all listed variables/assignments will be unset. If the empty string is assigned to this option, the list of environment variables/assignments to unset is reset. If a variable assignment is specified (that is: a variable name, followed by `=`, followed by its value), then any environment variable matching this precise assignment is removed. If a variable name is specified (that is a variable name without any following `=` or value), then any assignment matching the variable name, regardless of its value is removed. Note that the effect of `UnsetEnvironment=` is applied as final step when the environment list passed to executed processes is compiled. That means it may undo assignments from any configuration source, including assignments made through `Environment=` or `EnvironmentFile=`, inherited from the system manager's global set of environment variables, inherited via `PassEnvironment=`, set by the service manager itself (such as `$NOTIFY_SOCKET` and such), or set by a PAM module (in case `PAMName=` is used). Note that variable expansion in the command lines of `ExecStart=` and friends is not affected by this option, as it happens before the unsetting is applied.

See "Environment Variables in Spawned Processes" below for a description of how those settings combine to form the inherited environment. See [environ(7)](https://man7.org/linux/man-pages/man7/environ.7.html) for general information about environment variables.

Added in version 235.
