---
title: "pam"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/pam.html"
license: "MIT"
options: 3
---

# pam

## `pam.sessionVariables`

Environment variables that will be set for the PAM session. The variable values must be as described in `pam_env.conf(5)`.

Note, this option will become deprecated in the future and its use is therefore discouraged.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  EDITOR = "vim";
}
```

**Declared in:** [home-manager/modules/misc/pam.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/pam.nix)

## `pam.yubico.authorizedYubiKeys.ids`

List of authorized YubiKey token IDs. Refer to <https://developers.yubico.com/yubico-pam> for details on how to obtain the token ID of a YubiKey.

**Type:** `list of string of length 12`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/misc/pam.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/pam.nix)

## `pam.yubico.authorizedYubiKeys.path`

File path to write the authorized YubiKeys, relative to `HOME`.

**Type:** `string`

**Default:**

```nix
".yubico/authorized_yubikeys"
```

**Declared in:** [home-manager/modules/misc/pam.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/pam.nix)
