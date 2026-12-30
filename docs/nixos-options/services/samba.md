---
title: "services.samba"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.samba"
license: "MIT"
options: 16
---

# services.samba

## `services.samba.enable`

Whether to enable Samba, the SMB/CIFS protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.package`

The samba package to use.

**Type:** `package`

**Default:**

```nix
pkgs.samba
```

**Example:**

```nix
samba4Full
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.nmbd.enable`

Whether to enable Samba's nmbd, which replies to NetBIOS over IP name service requests. It also participates in the browsing protocols which make up the Windows "Network Neighborhood" view.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.nmbd.extraArgs`

Extra arguments to pass to the nmbd service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.nsswins`

Whether to enable WINS NSS (Name Service Switch) plug-in.

Enabling it allows applications to resolve WINS/NetBIOS names (a.k.a. Windows machine names) by transparently querying the winbindd daemon .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.openFirewall`

Whether to enable opening the default ports in the firewall for Samba.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.settings`

Configuration file for the Samba suite in ini format. This file is located in /etc/samba/smb.conf

Refer to <https://www.samba.org/samba/docs/current/man-html/smb.conf.5.html> for all available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{
  global = {
    "invalid users" = [
      "root"
    ];
    "passwd program" = "/run/wrappers/bin/passwd %u";
    security = "user";
  };
}
```

**Example:**

```nix
{
  global = {
    "invalid users" = [
      "root"
    ];
    "passwd program" = "/run/wrappers/bin/passwd %u";
    security = "user";
  };
  public = {
    browseable = "yes";
    comment = "Public samba share.";
    "guest ok" = "yes";
    path = "/srv/public";
    "read only" = "yes";
  };
}
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.settings.global."invalid users"`

List of users who are denied to login via Samba.

**Type:** `list of string`

**Default:**

```nix
[
  "root"
]
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.settings.global."passwd program"`

Path to a program that can be used to set UNIX user passwords.

**Type:** `string`

**Default:**

```nix
"/run/wrappers/bin/passwd %u"
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.settings.global.security`

Samba security type.

**Type:** `one of "auto", "user", "domain", "ads"`

**Default:**

```nix
"user"
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.smbd.enable`

Whether to enable Samba's smbd daemon.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.smbd.extraArgs`

Extra arguments to pass to the smbd service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.usershares.enable`

Whether to enable user-configurable Samba shares.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.usershares.group`

Name of the group members of which will be allowed to create usershares.

The group will be created automatically.

**Type:** `string`

**Default:**

```nix
"samba"
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.winbindd.enable`

Whether to enable Samba's winbindd, which provides a number of services to the Name Service Switch capability found in most modern C libraries, to arbitrary applications via PAM and ntlm_auth and to Samba itself.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)

## `services.samba.winbindd.extraArgs`

Extra arguments to pass to the winbindd service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/network-filesystems/samba.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba.nix)
