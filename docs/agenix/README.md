---
title: "agenix: age-encrypted secrets for NixOS and Home Manager"
source: "agenix"
url: "https://github.com/ryantm/agenix/blob/60b6a60f2503f93d131b74c2f7f8600dc6ffbb28/README.md"
license: "CC0-1.0"
---

# agenix: age-encrypted secrets for NixOS and Home Manager

[Read the documentation](https://ryantm.github.io/agenix/).

`agenix` encrypts secrets with SSH public keys so the encrypted files can be
stored and deployed with Nix. Its CLI creates and rekeys `.age` files; the
NixOS and Home Manager modules decrypt them at activation time for the
intended machine or user.

## Quick start

Add the NixOS module to your flake:

```nix
{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";
  inputs.agenix.url = "github:ryantm/agenix";

  outputs = { nixpkgs, agenix, ... }: {
    nixosConfigurations.my-host = nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      modules = [ agenix.nixosModules.default ./configuration.nix ];
    };
  };
}
```

In a secrets directory, create `agenix-rules.nix` listing the public SSH keys
allowed to decrypt each file. Then run
`nix run github:ryantm/agenix -- -e example.age` to create an encrypted
secret. Declare it in a NixOS module:

```nix
{
  age.secrets.example.file = ./secrets/example.age;
  # Use config.age.secrets.example.path wherever a service expects a secret file.
}
```

The [tutorial](tutorial.md) shows a complete rules file, key discovery,
installation, and deployment.

## Documentation

- [Installation](install-via-flakes.md) by flakes, [niv](install-via-niv.md), [nix-channel](install-via-nix-channel.md), or [fetchTarball](install-via-fetchtarball.md), including Home Manager installation.
- [NixOS module reference](reference.md#age-module-reference), [Home Manager module reference](reference.md#home-manager-module-reference), and [CLI reference](reference.md#agenix-cli-reference).
- [Threat model and warnings](threat-model-warnings.md) and [contributing and tests](contributing.md).

For help, use [GitHub issues](https://github.com/ryantm/agenix/issues).
