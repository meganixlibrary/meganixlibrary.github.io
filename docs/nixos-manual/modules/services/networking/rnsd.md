---
title: "RNSD"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#module-services-rnsd"
license: "MIT"
---

# RNSD

[Reticulum Network Stack](https://reticulum.network/) daemon (`rnsd`).

This module manages `rnsd` as a systemd service and stores runtime state under `/var/lib/rnsd`.

## Quickstart

A minimal setup:

```nix
{
  services.rnsd.enable = true;
}
```

With custom settings and a persistent identity:

```nix
{
  services.rnsd = {
    enable = true;

    identityFile = "<path-to-rnsd-identity-file>";

    settings = {
      reticulum = {
        enable_transport = true;
        share_instance = true;
        instance_name = "default";
        shared_instance_type = "unix";
      };
      interfaces = {
        auto = {
          type = "AutoInterface";
          enabled = true;
        };
      };
      openMulticastPorts = true;
    };
  };
}
```

At startup, settings provided through [`services.rnsd.settings`](../../../../nixos-options/services/rnsd.md#servicesrnsdsettings) and [`services.rnsd.identityFile`](../../../../nixos-options/services/rnsd.md#servicesrnsdidentityfile) are copied into the service state directory with restrictive permissions.

## Hardware Access

If `rnsd` must access serial devices (for example `/dev/ttyACM0`), add the service user to additional groups:

```nix
{
  services.rnsd = {
    enable = true;
    extraGroups = [ "dialout" ];
  };
}
```

See [`services.rnsd.extraGroups`](../../../../nixos-options/services/rnsd.md#servicesrnsdextragroups) for details.

## Health Check

You can optionally wait for `rnsd` to become responsive during startup using `rnstatus`:

```nix
{
  services.rnsd = {
    enable = true;

    healthCheck = {
      enable = true;
      intervalSeconds = 2;
      timeoutSeconds = 120;
    };
  };
}
```

When enabled, startup fails if `rnstatus` does not succeed before [`services.rnsd.healthCheck.timeoutSeconds`](../../../../nixos-options/services/rnsd.md#servicesrnsdhealthchecktimeoutseconds).
