---
title: "services.glusterfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.glusterfs"
license: "MIT"
options: 11
---

# services.glusterfs

## `services.glusterfs.enable`

Whether to enable GlusterFS Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.enableGlustereventsd`

Whether to enable the GlusterFS Events Daemon

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.extraFlags`

Extra flags passed to the GlusterFS daemon

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.killMode`

The systemd KillMode to use for glusterd.

glusterd spawns other daemons like gsyncd. If you want these to stop when glusterd is stopped (e.g. to ensure that NixOS config changes are reflected even for these sub-daemons), set this to 'control-group'. If however you want running volume processes (glusterfsd) and thus gluster mounts not be interrupted when glusterd is restarted (for example, when you want to restart them manually at a later time), set this to 'process'.

**Type:** `one of "control-group", "process", "mixed", "none"`

**Default:**

```nix
"control-group"
```

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.logLevel`

Log level used by the GlusterFS daemon

**Type:** `one of "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL", "TRACE", "NONE"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.stopKillTimeout`

The systemd TimeoutStopSec to use.

After this time after having been asked to shut down, glusterd (and depending on the killMode setting also its child processes) are killed by systemd.

The default is set low because GlusterFS (as of 3.10) is known to not tell its children (like gsyncd) to terminate at all.

**Type:** `string`

**Default:**

```nix
"5s"
```

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.tlsSettings`

Make the server communicate via TLS. This means it will only connect to other gluster servers having certificates signed by the same CA.

Enabling this will create a file `/var/lib/glusterd/secure-access`. Disabling will delete this file again.

See also: <https://gluster.readthedocs.io/en/latest/Administrator%20Guide/SSL/>

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.tlsSettings.caCert`

Path certificate authority used to sign the cluster certificates.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.tlsSettings.tlsKeyPath`

Path to the private key used for TLS.

**Type:** `string`

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.tlsSettings.tlsPem`

Path to the certificate used for TLS.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)

## `services.glusterfs.useRpcbind`

Enable use of rpcbind. This is required for Gluster's NFS functionality.

You may want to turn it off to reduce the attack surface for DDoS reflection attacks.

See <https://davelozier.com/glusterfs-and-rpcbind-portmap-ddos-reflection-attacks/> and <https://bugzilla.redhat.com/show_bug.cgi?id=1426842> for details.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/glusterfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/glusterfs.nix)
