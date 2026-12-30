---
title: "homectl(1): Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Options"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Options

The following general options are understood (further options that control the various properties of user records managed by `systemd-homed.service` are documented further down):

## `--identity=FILE`

Read the user's JSON record from the specified file. If passed as `-` read the user record from standard input. The supplied JSON object must follow the structure documented in [JSON User Records](https://systemd.io/USER_RECORD). This option may be used in conjunction with the `create` and `update` commands (see below), where it allows configuring the user record in JSON as-is, instead of setting the individual user record properties (see below).

Added in version 245.

## `--json=FORMAT`, `-j`

Controls whether to output the user record in JSON format, if the `inspect` command (see below) is used. Takes one of `pretty`, `short` or `off`. If `pretty` human-friendly whitespace and newlines are inserted in the output to make the JSON data more readable. If `short` all superfluous whitespace is suppressed. If `off` (the default) the user information is not shown in JSON format but in a friendly human-readable formatting instead. The `-j` option picks `pretty` when run interactively and `short` otherwise.

Added in version 245.

## `--export-format=FORMAT`, `-E`, `-EE`

When used with the `inspect` verb in JSON mode (see above) may be used to suppress certain aspects of the JSON user record on output. Specifically, if `stripped` format is used the binding and runtime fields of the record are removed. If `minimal` format is used the cryptographic signature is removed too. If `full` format is used the full JSON record is shown (this is the default). This option is useful for copying an existing user record to a different system in order to create a similar user there with the same settings. Specifically: `homectl inspect -EE | ssh root@othersystem homectl create -i-` may be used as simple command line for replicating a user on another host. `-E` is equivalent to `-j --export-format=stripped`, `-EE` to `-j --export-format=minimal`. Note that when replicating user accounts user records acquired in `stripped` mode will retain the original cryptographic signatures and thus may only be modified when the private key to update them is available on the destination machine. When replicating users in `minimal` mode, the signature is removed during the replication and thus the record will be implicitly signed with the key of the destination machine and may be updated there without any private key replication.

Added in version 245.

## `--offline`

Do not attempt to update the copy of the user record and blob directory that is embedded inside of the home area. This allows for operation on home areas that are absent, or without needing to authenticate as the user being modified.

Added in version 256.

## `--key-name=`

When used with the `add-signing-key` command, specify or override the name under which to store the public key being added. The specified name can be chosen freely, but must be suffixed with `.public`. If this option is not used the name is derived from the specified filename. If a key is read from standard input this option is mandatory in order to provide a suitable name for the key being added.

Added in version 258.

## `--seize=`

Takes a boolean argument. When used with `create` or `register`, controls whether to strip cryptographic signatures from the provided JSON user records, which has the effect of signing them with the local signing key (`local.public`) instead. If this switch is set to true, added user records hence become locally managed (and thus can be modified locally), while if it is set to false the user records remain managed and owned by its origin (and thus cannot be modified locally). This switch defaults to true for `create` and false for `register`.

Added in version 258.

## `--prompt-new-user`

If used in conjunction with `firstboot` and no regular user account exists on the system so far the tool will interactively query for user information and create an account.

Added in version 256.

## `--prompt-shell=`

Takes a boolean argument. Controls whether to interactively query for a login shell, if `firstboot --prompt-new-user` is used. Defaults to true.

Added in version 259.

## `--prompt-groups=`

Takes a boolean argument. Controls whether to interactively query for auxiliary groups to add the new user to, if `firstboot --prompt-new-user` is used. Defaults to true.

Added in version 259.

## `--chrome=`

Takes a boolean argument. By default the interactive user creation via `firstboot --prompt-new-user` screen will show reverse color "chrome" bars at the top and the bottom of the terminal screen, which may be disabled by setting this option to false.

Added in version 259.

## `--mute-console=`

Takes a boolean argument. If true kernel log output and service manager status output to the system console is temporarily disabled while `firstboot --prompt-new-user` is running, so that its own output is not interrupted. Defaults to false.

Added in version 259.

## `--match=this|other|any|auto`, `-A`, `-N`, `-T`

Option `--match=` takes one of `this`, `other`, `any` or `auto`. Some user record settings can be defined to match only specific machines, or all machines but one, or all machines. With this switch it is possibly to control to which machines to apply the settings appearing on the command line after it. If `this` is specified the setting will only apply to the local system (positive match), if `other` it will apply to all but the local system (negative match), if `any` it will apply to all systems (unless there's a matching positive or negative per-machine setting). If `auto` returns to the default logic: whether a setting applies by default to the local system or all systems depends on the option in question.

Note that only some user record settings can be conditioned like this. This option has no effect on the others and is ignored there. This option may appear multiple times in a single command line to apply settings conditioned by different matches to the same user record. See [JSON User Records](https://systemd.io/USER_RECORD) for details on which settings may be used with such per-machine matching and which ones may not.

`-A` is a shortcut for `--match=any`, `-T` is short for `--match=this` and `-N` is short for `--match=other`.

Here's an example call that sets the storage field to `luks` on the local system, but to `cifs` on all others:

```
# homectl update lennart -T --storage=luks -N --storage=cifs
```

Added in version 258.

## `-H`, `--host=`

Execute the operation remotely. Specify a hostname, or a username and hostname separated by `@`, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by `:`, and then a container name, separated by `/`, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with `machinectl -H HOST`. Put IPv6 addresses in brackets.

## `-M`, `--machine=`

Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating `@` character. If the special string `.host` is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: `--user --machine=lennart@.host`). If the `@` syntax is not used, the connection is made as root user. If the `@` syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and `.host` are implied.

## `--no-pager`

Do not pipe output into a pager.

## `--no-legend`

Do not print the legend, i.e. column headers and the footer with hints.

## `--no-ask-password`

Do not query the user for authentication for privileged operations.

## `-h`, `--help`

Print a short help text and exit.

## `--version`

Print a short version string and exit.
