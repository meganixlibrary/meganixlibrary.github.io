---
title: "services.sssd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sssd"
license: "MIT"
options: 7
---

# services.sssd

## `services.sssd.enable`

Whether to enable the System Security Services Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/sssd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/sssd.nix)

## `services.sssd.config`

Contents of `sssd.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  [sssd]
  services = nss, pam
  domains = shadowutils
  
  [nss]
  
  [pam]
  
  [domain/shadowutils]
  id_provider = proxy
  proxy_lib_name = files
  auth_provider = proxy
  proxy_pam_target = sssd-shadowutils
  proxy_fast_alias = True
''
```

**Declared in:** [nixos/modules/services/misc/sssd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/sssd.nix)

## `services.sssd.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets may be passed to the service without adding them to the world-readable Nix store, by specifying placeholder variables as the option value in Nix and setting these variables accordingly in the environment file.

```
  # snippet of sssd-related config
  [domain/LDAP]
  ldap_default_authtok = $SSSD_LDAP_DEFAULT_AUTHTOK
```

```
  # contents of the environment file
  SSSD_LDAP_DEFAULT_AUTHTOK=verysecretpassword
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/sssd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/sssd.nix)

## `services.sssd.kcm`

Whether to use SSS as a Kerberos Cache Manager (KCM). Kerberos will be configured to cache credentials in SSS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/sssd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/sssd.nix)

## `services.sssd.settings`

Contents of `sssd.conf`.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "domain/shadowutils" = {
    auth_provider = "proxy";
    id_provider = "proxy";
    proxy_fast_alias = true;
    proxy_lib_name = "files";
    proxy_pam_target = "sssd-shadowutils";
  };
  nss = { };
  pam = { };
  sssd = {
    domains = "shadowutils";
    services = "nss, pam";
  };
}
```

**Declared in:** [nixos/modules/services/misc/sssd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/sssd.nix)

## `services.sssd.sshAuthorizedKeysIntegration`

Whether to make sshd look up authorized keys from SSS. For this to work, the `ssh` SSS service must be enabled in the sssd configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/sssd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/sssd.nix)

## `services.sssd.subIDsIntegration`

Whether to use SSS as a source for subuid and subgid.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/sssd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/sssd.nix)
