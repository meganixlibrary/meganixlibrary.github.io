---
title: "System Requirements: nixos-anywhere"
source: "nixos-anywhere"
url: "https://nix-community.github.io/nixos-anywhere/requirements.html"
license: "MIT"
---

# System Requirements: nixos-anywhere

**_Install NixOS everywhere via ssh_**

## Requirements

### Source Machine

1. **Supported Systems:**
   - Linux or macOS computers with Nix installed.
   - NixOS
   - Windows systems using WSL2.

2. **Nix Installation:** If Nix is not yet installed on your system, refer to
   the [nix installation page](https://nixos.org/download#download-nix).

### Destination Machine

The machine must be reachable over the public internet or local network.
Nixos-anywhere does not support wifi networks. If a VPN is needed, define a
custom installer via the --kexec flag which connects to your VPN.

1. **Direct Boot Option:**
   - Must be already running a NixOS installer.

2. **Alternative Boot Options:** If not booting directly from a NixOS installer
   image:
   - **Architecture & Support:** Must be operating on:
     - x86-64 or aarch64 Linux systems with kexec support. Note: While most
       x86-64 Linux systems support kexec, if you're using an architecture other
       than those mentioned, you may need to specify a
       [different kexec image](https://github.com/nix-community/nixos-anywhere/blob/1216c610c2fe8e301d41bf6867b63d6ed1f96e4d/docs/howtos/INDEX.md#using-your-own-kexec-image)
       manually.
   - **Memory Requirements:**
     - At least 1.5 GB of RAM (excluding swap space).
