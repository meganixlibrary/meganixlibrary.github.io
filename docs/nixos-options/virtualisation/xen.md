---
title: "virtualisation.xen"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.xen"
license: "MIT"
options: 38
---

# virtualisation.xen

## `virtualisation.xen.enable`

Whether to enable the Xen Project Hypervisor, a virtualisation technology defined as a *type-1 hypervisor*, which allows multiple virtual machines, known as *domains*, to run concurrently on the physical machine. NixOS runs as the privileged *Domain 0*. This option requires a reboot into a Xen kernel to take effect.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.package`

The Xen Hypervisor package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xen
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.boot.bios.path`

Path to the Xen `multiboot` binary used for BIOS booting. Unless you're building your own Xen derivation, you should leave this option as the default value.

**Type:** `absolute path`

**Default:**

```nix
${config.virtualisation.xen.package.boot}/${config.virtualisation.xen.package.multiboot}
```

**Example:**

```nix
${config.virtualisation.xen.package}/boot/xen-${config.virtualisation.xen.package.upstreamVersion}
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.boot.builderVerbosity`

The boot entry builder script should be called with exactly one of the following arguments in order to specify its verbosity:

- `quiet` supresses all messages.

- `default` adds a simple "Installing Xen Project Hypervisor boot entries...done." message to the script.

- `info` is the same as `default`, but it also prints a diff with information on which generations were altered.

  - This option adds two extra dependencies to the script: `diffutils` and `bat`.

- `debug` prints information messages for every single step of the script.

This option does not alter the actual functionality of the script, just the number of messages printed when rebuilding the system.

**Type:** `one of "default", "info", "debug", "quiet"`

**Default:**

```nix
"default"
```

**Example:**

```nix
"info"
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.boot.efi.path`

Path to xen.efi. `pkgs.xen` is patched to install the xen.efi file on `$boot/boot/xen.efi`, but an unpatched Xen build may install it somewhere else, such as `$out/boot/efi/efi/nixos/xen.efi`. Unless you're building your own Xen derivation, you should leave this option as the default value.

**Type:** `absolute path`

**Default:**

```nix
${config.virtualisation.xen.package.boot}/${config.virtualisation.xen.package.efi}
```

**Example:**

```nix
${config.virtualisation.xen.package}/boot/efi/efi/nixos/xen-${config.virtualisation.xen.package.upstreamVersion}.efi
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.boot.params`

Xen Command Line parameters passed to Domain 0 at boot time.

> **Note:** Note: these are different from [`boot.kernelParams`](../boot.md#bootkernelparams). See the [Xen documentation](https://xenbits.xenproject.org/docs/unstable/misc/xen-command-line.html) for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "iommu=force:true,qinval:true,debug:true"
  "noreboot=true"
  "vga=ask"
]
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.debug`

Whether to enable Xen debug features for Domain 0. This option enables some hidden debugging tests and features, and should not be used in production.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.dom0Resources.maxMemory`

Maximum amount of memory (in MiB) that Domain 0 can dynamically allocate to itself. Does nothing if set to the same amount as virtualisation.xen.memory, or if that option is set to 0.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
config.virtualisation.xen.dom0Resources.memory
```

**Example:**

```nix
1024
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.dom0Resources.maxVCPUs`

Amount of virtual CPU cores allocated to Domain 0 on boot. If set to 0, all cores are assigned to Domain 0, and unprivileged domains will compete with Domain 0 for CPU time.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Example:**

```nix
4
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.dom0Resources.memory`

Amount of memory (in MiB) allocated to Domain 0 on boot. If set to 0, all memory is assigned to Domain 0, and unprivileged domains will compete with Domain 0 for free RAM.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Example:**

```nix
512
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.domains.extraConfig`

Options defined here will override the defaults for xendomains. The default options can be seen in the file included from /etc/default/xendomains.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
XENDOMAINS_SAVE=/persist/xen/save
XENDOMAINS_RESTORE=false
XENDOMAINS_CREATE_USLEEP=10000000
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.qemu.package`

The QEMU (with Xen Hypervisor support) package to use.

**Type:** `package`

**Default:**

```nix
pkgs.qemu_xen
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.qemu.pidFile`

Path to the QEMU PID file.

**Type:** `absolute path`

**Default:**

```nix
"/run/xen/qemu-dom0.pid"
```

**Example:**

```nix
"/var/run/xen/qemu-dom0.pid"
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.package`

The oxenstored package to use. This is only used if the Xen Store Daemon being used is the newer OCaml-based store. The legacy C-based store is always included.

**Type:** `package`

**Default:**

```nix
pkgs.ocamlPackages.oxenstored
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.path`

Path to the Xen Store Daemon. This option is useful to switch between the legacy C-based Xen Store Daemon, and the newer OCaml-based Xen Store Daemon, `oxenstored`.

**Type:** `absolute path`

**Default:**

```nix
${config.virtualisation.xen.store.package}/bin/oxenstored
```

**Example:**

```nix
${config.virtualisation.xen.package}/bin/xenstored
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings`

The OCaml-based Xen Store Daemon configuration. This option does nothing with the C-based `xenstored`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  conflict = {
    burstLimit = 15.0;
    maxHistorySeconds = 0.12;
  };
  enableMerge = false;
  quota = {
    enable = true;
    maxWatchEvents = 2048;
  };
  xenstored = {
    log = {
      file = "/dev/null";
      level = "info";
    };
  };
}
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.enableMerge`

Whether to enable transaction merge support.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.conflict.burstLimit`

Limits applied to domains whose writes cause other domains' transaction commits to fail. Must include decimal point.

The burst limit is the number of conflicts a domain can cause to fail in a short period; this value is used for both the initial and the maximum value of each domain's conflict-credit, which falls by one point for each conflict caused, and when it reaches zero the domain's requests are ignored.

**Type:** `nonnegative floating point number, meaning >=0`

**Default:**

```nix
5.0
```

**Example:**

```nix
15.0
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.conflict.maxHistorySeconds`

Limits applied to domains whose writes cause other domains' transaction commits to fail. Must include decimal point.

The conflict-credit is replenished over time: one point is issued after each conflict.maxHistorySeconds, so this is the minimum pause-time during which a domain will be ignored.

**Type:** `nonnegative floating point number, meaning >=0`

**Default:**

```nix
0.05
```

**Example:**

```nix
1.0
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.conflict.rateLimitIsAggregate`

If the conflict.rateLimitIsAggregate option is `true`, then after each tick one point of conflict-credit is given to just one domain: the one at the front of the queue. If `false`, then after each tick each domain gets a point of conflict-credit.

In environments where it is known that every transaction will involve a set of nodes that is writable by at most one other domain, then it is safe to set this aggregate limit flag to `false` for better performance. (This can be determined by considering the layout of the xenstore tree and permissions, together with the content of the transactions that require protection.)

A transaction which involves a set of nodes which can be modified by multiple other domains can suffer conflicts caused by any of those domains, so the flag must be set to `true`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.perms.enable`

Whether to enable the node permission system.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.perms.enableWatch`

Whether to enable the watch permission system.

When this is set to `true`, unprivileged guests can only get watch events for xenstore entries that they would've been able to read.

When this is set to `false`, unprivileged guests may get watch events for xenstore entries that they cannot read. The watch event contains only the entry name, not the value. This restores behaviour prior to [XSA-115](https://xenbits.xenproject.org/xsa/advisory-115.html).

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.persistent`

Whether to activate the filed base backend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.pidFile`

Path to the Xen Store Daemon PID file.

**Type:** `absolute path`

**Default:**

```nix
"/run/xen/xenstored.pid"
```

**Example:**

```nix
"/var/run/xen/xenstored.pid"
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.quota.enable`

Whether to enable the quota system.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.quota.maxEntity`

Entity limit for transactions.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1000
```

**Example:**

```nix
1024
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.quota.maxOutstanding`

Maximum outstanding requests, i.e. in-flight requests / domain.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1024
```

**Example:**

```nix
1024
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.quota.maxPath`

Path limit for the quota system.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1024
```

**Example:**

```nix
1024
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.quota.maxRequests`

Maximum number of requests per transaction.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1024
```

**Example:**

```nix
1024
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.quota.maxSize`

Size limit for transactions.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
2048
```

**Example:**

```nix
4096
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.quota.maxWatch`

Maximum number of watches by the Xenstore Watchdog.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
100
```

**Example:**

```nix
256
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.quota.maxWatchEvents`

Maximum number of outstanding watch events per watch.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1024
```

**Example:**

```nix
2048
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.quota.transaction`

Maximum number of transactions.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
10
```

**Example:**

```nix
50
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.ringScanInterval`

Perodic scanning for all the rings as a safenet for lazy clients. Define the interval in seconds; set to a negative integer to disable.

**Type:** `nonzero signed integer, meaning !=0`

**Default:**

```nix
20
```

**Example:**

```nix
30
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.xenstored.accessLog.file`

Path to the Xen Store access log file.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/xen/xenstored-access.log"
```

**Example:**

```nix
"/var/log/security/xenstored-access.log"
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.xenstored.log.file`

Path to the Xen Store log file.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/xen/xenstored.log"
```

**Example:**

```nix
"/dev/null"
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.store.settings.xenstored.log.level`

Logging level for the Xen Store.

**Type:** `null or one of "debug", "info", "warn", "error"`

**Default:**

```nix
if (config.virtualisation.xen.trace == true) then "debug" else null
```

**Example:**

```nix
"error"
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)

## `virtualisation.xen.trace`

Whether to enable Xen debug tracing and logging for Domain 0.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/xen-dom0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/xen-dom0.nix)
