---
title: "virtualisation.credentials"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.credentials"
license: "MIT"
options: 4
---

# virtualisation.credentials

## `virtualisation.credentials`

Credentials to pass to the VM or container using systemd's credential system.

See [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html), [`systemd-creds(1)`](https://www.freedesktop.org/software/systemd/man/systemd-creds.html) and https://systemd.io/CREDENTIALS/ for more information about systemd credentials.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  database-password = {
    text = "my-secret-password";
  };
  ssl-cert = {
    source = "./cert.pem";
  };
  binary-key = {
    source = "./private.der";
  };
}
```

**Declared in:** [nixos/modules/virtualisation/credentials-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/credentials-options.nix), [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.credentials.<name>.mechanism`

The mechanism used to pass the credential to the VM.

**Type:** `one of "fw_cfg", "smbios"`

**Default:**

```nix
if pkgs.stdenv.hostPlatform.isx86 then "smbios" else "fw_cfg"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.credentials.<name>.source`

Source file on the host containing the credential data.

**Type:** `null or path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/credentials-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/credentials-options.nix)

## `virtualisation.credentials.<name>.text`

Text content of the credential.

For binary data or when the credential content should come from an existing file, use `source` instead.

> **Warning:** The text here is stored in the host's nix store as a file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/credentials-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/credentials-options.nix)
