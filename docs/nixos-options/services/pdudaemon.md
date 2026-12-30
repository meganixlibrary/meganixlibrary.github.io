---
title: "services.pdudaemon"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pdudaemon"
license: "MIT"
options: 8
---

# services.pdudaemon

## `services.pdudaemon.enable`

Whether to enable PDUDaemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/pdudaemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pdudaemon.nix)

## `services.pdudaemon.package`

The pdudaemon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pdudaemon
```

**Declared in:** [nixos/modules/services/hardware/pdudaemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pdudaemon.nix)

## `services.pdudaemon.bindAddress`

Bind address for the PDUDaemon.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/hardware/pdudaemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pdudaemon.nix)

## `services.pdudaemon.listener`

Which kind of listener to provide.

**Type:** `one of "http", "tcp"`

**Default:**

```nix
"http"
```

**Declared in:** [nixos/modules/services/hardware/pdudaemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pdudaemon.nix)

## `services.pdudaemon.logLevel`

PDUDaemon log level.

**Type:** `one of "debug", "info", "warning", "error"`

**Default:**

```nix
"error"
```

**Declared in:** [nixos/modules/services/hardware/pdudaemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pdudaemon.nix)

## `services.pdudaemon.openFirewall`

Whether to automatically open the PDUDaemon listen port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/pdudaemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pdudaemon.nix)

## `services.pdudaemon.pdus`

Structural pdus section of PDUDaemon's pdudaemon.conf. Refer to <https://github.com/pdudaemon/pdudaemon/blob/main/share/pdudaemon.conf> for more examples.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cbs350-poe-switch = {
    driver = "snmpv1";
    community = "private";
    oid = ".1.3.6.1.2.1.105.1.1.1.3.1.*;
    onsetting = 1;
    offsetting = 2;
  };
  energenie = {
    driver = "EG-PMS";
    device = "aa:bb:cc:xx:yy";
  };
  local = {
    driver = "localcmdline";
  };
};
```

**Declared in:** [nixos/modules/services/hardware/pdudaemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pdudaemon.nix)

## `services.pdudaemon.port`

Port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
16421
```

**Declared in:** [nixos/modules/services/hardware/pdudaemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pdudaemon.nix)
