---
title: "Recovery Shell"
source: "nixos-wsl"
url: "https://github.com/nix-community/NixOS-WSL/blob/bd3c54998610e86ff6531b879fb8d70b6cfda271/docs/src/troubleshooting/recovery-shell.md"
license: "Apache-2.0"
---

# Recovery Shell

A recovery shell can be started with

```powershell
wsl -d NixOS --system --user root -- /mnt/wslg/distro/bin/nixos-wsl-recovery
```

This will load the WSL "system" distribution, activate your configuration,
then chroot into your NixOS system, similar to what `nixos-enter` would do
on a normal NixOS install.

You can choose an older generation to load with

```powershell
wsl -d NixOS --system --user root -- /mnt/wslg/distro/bin/nixos-wsl-recovery --system /nix/var/nix/profiles/system-42-link
```

(note that the path is relative to the new root)
