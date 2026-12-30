---
title: "services.slurm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.slurm"
license: "MIT"
options: 31
---

# services.slurm

## `services.slurm.enableSrunX11`

If enabled srun will accept the option "--x11" to allow for X11 forwarding from within an interactive session or a batch job. This activates the slurm-spank-x11 module. Note that this option also enables `services.openssh.forwardX11` on the client.

This option requires slurm to be compiled without native X11 support. The default behavior is to re-compile the slurm package with native X11 support disabled if this option is set to true.

To use the native X11 support add `PrologFlags=X11` in `extraConfig`. Note that this method will only work RSA SSH host keys.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.enableStools`

Whether to provide a `slurm.conf` file. Enable this option if you do not run a slurm daemon on this host (i.e. `server.enable` and `client.enable` are `false`) but you still want to run slurm commands from this host.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.package`

The slurm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.slurm
```

**Example:**

```nix
slurm-full
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.client.enable`

Whether to enable slurm client daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.clusterName`

Necessary to distinguish accounting records in a multi-cluster environment.

**Type:** `string`

**Default:**

```nix
"default"
```

**Example:**

```nix
"myCluster"
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.controlAddr`

Name that ControlMachine should be referred to in establishing a communications path.

**Type:** `null or string`

**Default:**

```nix
config.services.slurm.controlMachine
```

**Example:**

```nix
null
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.controlMachine`

The short hostname of the machine where SLURM control functions are executed (i.e. the name returned by the command "hostname -s", use "tux001" rather than "tux001.my.com").

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
null
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.dbdserver.enable`

Whether to enable SlurmDBD service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.dbdserver.dbdHost`

Hostname of the machine where `slurmdbd` is running (i.e. name returned by `hostname -s`).

**Type:** `string`

**Default:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.dbdserver.extraConfig`

Extra configuration for `slurmdbd.conf` See also: `slurmdbd.conf(8)`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.dbdserver.storagePassFile`

Path to file with database password. The content of this will be used to create the password for the `StoragePass` option.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.dbdserver.storageUser`

Database user name.

**Type:** `string`

**Default:**

```nix
config.services.slurm.user
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.extraCgroupConfig`

Extra configuration for `cgroup.conf`. This file is used when `procTrackType=proctrack/cgroup`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.extraConfig`

Extra configuration options that will be added verbatim at the end of the slurm configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.extraConfigPaths`

Slurm expects config files for plugins in the same path as `slurm.conf`. Add extra nix store paths that should be merged into same directory as `slurm.conf`.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.extraPlugstackConfig`

Extra configuration that will be added to the end of `plugstack.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.mpi.PmixCliTmpDirBase`

Base path for PMIx temporary files.

**Type:** `string`

**Default:**

```nix
"/tmp/pmix"
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.mpi.extraMpiConfig`

Extra configuration for that will be added to `mpi.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.nodeName`

Name that SLURM uses to refer to a node (or base partition for BlueGene systems). Typically this would be the string that "/bin/hostname -s" returns. Note that now you have to write node's parameters after the name.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "linux[1-32] CPUs=1 State=UNKNOWN" ];
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.partitionName`

Name by which the partition may be referenced. Note that now you have to write the partition's parameters after the name.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "debug Nodes=linux[1-32] Default=YES MaxTime=INFINITE State=UP" ];
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.procTrackType`

Plugin to be used for process tracking on a job step basis. The slurmd daemon uses this mechanism to identify all processes which are children of processes it spawns for a user job step.

**Type:** `string`

**Default:**

```nix
"proctrack/linuxproc"
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.rest.enable`

Whether to enable slurm REST daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.rest.environment`

Environment variables to set for the slurmrestd daemon, see slurmrestd(8).

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.rest.environment.SLURMRESTD_DEBUG`

Set debug level explicitly. Valid values are 0-9, or the same string values as the debug options such as SlurmctldDebug in slurm.conf(5).

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.rest.environment.SLURMRESTD_LISTEN`

Comma-delimited list of host:port pairs or unix sockets to listen on.

**Type:** `string`

**Default:**

```nix
":6820"
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.rest.environment.SLURM_JWT`

This variable must be set to use JWT token authentication.

**Type:** `string`

**Default:**

```nix
"daemon"
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.rest.options`

Extra command-line options to pass to slurmrestd.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.server.enable`

Whether to enable the slurm control daemon. Note that the standard authentication method is "munge". The "munge" service needs to be provided with a password file in order for slurm to work properly (see `services.munge.password`).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.server.flags`

Flags passed to `slurmctld` daemon, see `slurmctld(8)`. Special characters are properly escaped.

**Type:** `attribute set of (string or boolean or floating point number or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  L = "/var/log/file with space.log";
  i = true;
  n = 10;
  systemd = true;
}
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.stateSaveLocation`

Directory into which the Slurm controller, slurmctld, saves its state.

**Type:** `string`

**Default:**

```nix
"/var/spool/slurmctld"
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)

## `services.slurm.user`

Set this option when you want to run the slurmctld daemon as something else than the default slurm user "slurm". Note that the UID of this user needs to be the same on all nodes.

**Type:** `string`

**Default:**

```nix
"slurm"
```

**Declared in:** [nixos/modules/services/computing/slurm/slurm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/slurm/slurm.nix)
