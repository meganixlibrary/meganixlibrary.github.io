---
title: "services.dbus"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dbus"
license: "MIT"
options: 5
---

# services.dbus

## `services.dbus.packages`

Packages whose D-Bus configuration files should be included in the configuration of the D-Bus system-wide or session-wide message bus. Specifically, files in the following directories will be included into their respective DBus configuration paths: `«pkg»/etc/dbus-1/system.d` `«pkg»/share/dbus-1/system.d` `«pkg»/share/dbus-1/system-services` `«pkg»/etc/dbus-1/session.d` `«pkg»/share/dbus-1/session.d` `«pkg»/share/dbus-1/services`

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/system/dbus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/dbus.nix)

## `services.dbus.apparmor`

AppArmor mode for dbus.

`enabled` enables mediation when it's supported in the kernel, `disabled` always disables AppArmor even with kernel support, and `required` fails when AppArmor was not found in the kernel.

**Type:** `one of "enabled", "disabled", "required"`

**Default:**

```nix
"disabled"
```

**Declared in:** [nixos/modules/services/system/dbus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/dbus.nix)

## `services.dbus.brokerPackage`

The dbus-broker package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dbus-broker
```

**Declared in:** [nixos/modules/services/system/dbus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/dbus.nix)

## `services.dbus.dbusPackage`

The dbus package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dbus
```

**Declared in:** [nixos/modules/services/system/dbus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/dbus.nix)

## `services.dbus.implementation`

The implementation to use for the message bus defined by the D-Bus specification. Can be either the classic dbus daemon or dbus-broker, which aims to provide high performance and reliability, while keeping compatibility to the D-Bus reference implementation.

**Type:** `one of "dbus", "broker"`

**Default:**

```nix
"broker"
```

**Declared in:** [nixos/modules/services/system/dbus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/dbus.nix)
