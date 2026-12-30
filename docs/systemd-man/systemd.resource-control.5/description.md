---
title: "systemd.resource-control(5): Description"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.resource-control.html#Description"
license: "LGPL-2.1-or-later"
summary: "Resource control unit settings"
part_of: "systemd.resource-control.5.md"
---

# systemd.resource-control(5): Description

Unit configuration files for services, slices, scopes, sockets, mount points, and swap devices share a subset of configuration options for resource control of spawned processes. Internally, this relies on the Linux Control Groups (cgroups) kernel concept for organizing processes in a hierarchical tree of named groups for the purpose of resource management.

This man page lists the configuration options shared by those six unit types. See [systemd.unit(5)](../systemd.unit.5.md) for the common options of all unit configuration files, and [systemd.slice(5)](../systemd.slice.5.md), [systemd.scope(5)](../systemd.scope.5.md), [systemd.service(5)](../systemd.service.5.md), [systemd.socket(5)](../systemd.socket.5.md), [systemd.mount(5)](../systemd.mount.5.md), and [systemd.swap(5)](../systemd.swap.5.md) for more information on the specific unit configuration files. The resource control configuration options are configured in the [Slice], [Scope], [Service], [Socket], [Mount], or [Swap] sections, depending on the unit type.

In addition, options which control resources available to programs *executed* by systemd are listed in [systemd.exec(5)](../systemd.exec.5.md). Those options complement options listed here.

## Enabling and disabling controllers

Controllers in the cgroup hierarchy are hierarchical, and resource control is realized by distributing resource assignments between siblings in branches of the cgroup hierarchy. There is no need to explicitly *enable* a cgroup controller for a unit. `systemd` will instruct the kernel to enable a controller for a given unit when this unit has configuration for a given controller. For example, when `CPUWeight=` is set, the `cpu` controller will be enabled, and when `TasksMax=` are set, the `pids` controller will be enabled. In addition, various controllers may be also be enabled explicitly via the `MemoryAccounting=`/`TasksAccounting=`/`IOAccounting=` settings. Because of how the cgroup hierarchy works, controllers will be automatically enabled for all parent units and for any sibling units starting with the lowest level at which a controller is enabled. Units for which a controller is enabled may be subject to resource control even if they do not have any explicit configuration.

Setting `Delegate=` enables any delegated controllers for that unit (see below). The delegatee may then enable controllers for its children as appropriate. In particular, if the delegatee is `systemd` (in the `user@.service` unit), it will repeat the same logic as the system instance and enable controllers for user units which have resource limits configured, and their siblings and parents and parents' siblings.

Controllers may be *disabled* for parts of the cgroup hierarchy with `DisableControllers=` (see below).

**Example 1. Enabling and disabling controllers**

```
                      -.slice
                     /       \
              /-----/         \--------------\
             /                                \
      system.slice                       user.slice
        /       \                          /      \
       /         \                        /        \
      /           \              user@42.service  user@1000.service
     /             \             Delegate=        Delegate=yes
a.service       b.slice                             /        \
CPUWeight=20   DisableControllers=cpu              /          \
                 /  \                      app.slice      session.slice
                /    \                     CPUWeight=100  CPUWeight=100
               /      \
       b1.service   b2.service
                    CPUWeight=1000
```

In this hierarchy, the `cpu` controller is enabled for all units shown except `b1.service` and `b2.service`. Because there is no explicit configuration for `system.slice` and `user.slice`, CPU resources will be split equally between them. Similarly, resources are allocated equally between children of `user.slice` and between the child slices beneath `user@1000.service`. Assuming that there is no further configuration of resources or delegation below slices `app.slice` or `session.slice`, the `cpu` controller would not be enabled for units in those slices and CPU resources would be further allocated using other mechanisms, e.g. based on nice levels. The manager for user 42 has delegation enabled without any controllers, i.e. it can manipulate its subtree of the cgroup hierarchy, but without resource control.

In the slice `system.slice`, CPU resources are split 1:6 for service `a.service`, and 5:6 for slice `b.slice`, because slice `b.slice` gets the default value of 100 for `cpu.weight` when `CPUWeight=` is not set.

`CPUWeight=` setting in service `b2.service` is neutralized by `DisableControllers=` in slice `b.slice`, so the `cpu` controller would not be enabled for services `b1.service` and `b2.service`, and CPU resources would be further allocated using other mechanisms, e.g. based on nice levels.

## Setting resource controls for a group of related units

As described in [systemd.unit(5)](../systemd.unit.5.md), the settings listed here may be set through the main file of a unit and drop-in snippets in `*.d/` directories. The list of directories searched for drop-ins includes names formed by repeatedly truncating the unit name after all dashes. This is particularly convenient to set resource limits for a group of units with similar names.

For example, every user gets their own slice `user-nnn.slice`. Drop-ins with local configuration that affect user 1000 may be placed in `/etc/systemd/system/user-1000.slice`, `/etc/systemd/system/user-1000.slice.d/*.conf`, but also `/etc/systemd/system/user-.slice.d/*.conf`. This last directory applies to all user slices.

See the [New Control Group Interfaces](https://systemd.io/CONTROL_GROUP_INTERFACE) for an introduction on how to make use of resource control APIs from programs.
