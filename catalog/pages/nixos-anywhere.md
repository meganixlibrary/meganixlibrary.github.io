# nixos-anywhere: the pages

Installing NixOS on a remote machine over SSH, with disko for the disks: quickstart, how-to guides (no operating system, secrets, IPv6, limited memory), command reference, Terraform modules.

- Source: `nixos-anywhere`, kind `ecosystem`, written by the project it describes.
- Pages: 20 in `docs/nixos-anywhere/`, 85 kB.
- Licence: MIT, text in [LICENSES/nixos-anywhere.txt](../../LICENSES/nixos-anywhere.txt).
- Upstream: <https://nix-community.github.io/nixos-anywhere/>, revision `1216c610c2fe` of 2026-12-30.

A start page comes first. Then come the pages that the page above them lists, in its order, and then the rest in the order of their paths. What is in a folder is under the page of that folder.

- [nixos-anywhere](../../docs/nixos-anywhere/README.md)
- [`howtos/`](../../docs/nixos-anywhere/howtos/) (10 pages)
  - [Using your own kexec image](../../docs/nixos-anywhere/howtos/custom-kexec.md)
  - [Repair installations without wiping data](../../docs/nixos-anywhere/howtos/disko-modes.md)
  - [Copying files to the new installation](../../docs/nixos-anywhere/howtos/extra-files.md)
  - [NixOS-anywhere on IPv6-only targets](../../docs/nixos-anywhere/howtos/ipv6.md)
  - [Kexec on Systems with Limited RAM](../../docs/nixos-anywhere/howtos/limited-ram.md)
  - [Nix-channels / NIX_PATH](../../docs/nixos-anywhere/howtos/nix-path.md)
  - [Installing on a machine with no operating system](../../docs/nixos-anywhere/howtos/no-os.md)
  - [Secrets and full disk encryption](../../docs/nixos-anywhere/howtos/secrets.md)
  - [Terraform](../../docs/nixos-anywhere/howtos/terraform.md)
  - [Use without flakes](../../docs/nixos-anywhere/howtos/use-without-flakes.md)
- [CLI](../../docs/nixos-anywhere/cli.md)
- [Quickstart Guide: nixos-anywhere](../../docs/nixos-anywhere/quickstart.md)
- [Reference Manual: nixos-anywhere](../../docs/nixos-anywhere/reference.md)
- [System Requirements: nixos-anywhere](../../docs/nixos-anywhere/requirements.md)
- [NixOS-Anywhere Terraform Modules Overview](../../docs/nixos-anywhere/terraform/README.md)
  - [All-in-one](../../docs/nixos-anywhere/terraform/all-in-one.md)
  - [Install](../../docs/nixos-anywhere/terraform/install.md)
  - [Nixos-rebuild](../../docs/nixos-anywhere/terraform/nixos-rebuild.md)
  - [Nix-build](../../docs/nixos-anywhere/terraform/nix-build.md)
