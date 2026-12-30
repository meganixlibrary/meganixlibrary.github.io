---
title: "security.googleOsLogin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.googleOsLogin"
license: "MIT"
options: 1
---

# security.googleOsLogin

## `security.googleOsLogin.enable`

Whether to enable Google OS Login.

The OS Login package enables the following components: AuthorizedKeysCommand to query valid SSH keys from the user's OS Login profile during ssh authentication phase. NSS Module to provide user and group information PAM Module for the sshd service, providing authorization and authentication support, allowing the system to use data stored in Google Cloud IAM permissions to control both, the ability to log into an instance, and to perform operations as root (sudo).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/google_oslogin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/google_oslogin.nix)
