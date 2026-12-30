---
title: "Samba"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#module-services-samba"
license: "MIT"
---

# Samba

[Samba](https://www.samba.org/), a SMB/CIFS file, print, and login server for Unix.

## Basic Usage

A minimal configuration looks like this:

```nix
{ services.samba.enable = true; }
```

This configuration automatically enables `smbd`, `nmbd` and `winbindd` services by default.

## Configuring

Samba configuration is located in the `/etc/samba/smb.conf` file.

### File share

This configuration will configure Samba to serve a `public` file share which is read-only and accessible without authentication:

```nix
{
  services.samba = {
    enable = true;
    settings = {
      "public" = {
        "path" = "/public";
        "read only" = "yes";
        "browsable" = "yes";
        "guest ok" = "yes";
        "comment" = "Public samba share.";
      };
    };
  };
}
```
