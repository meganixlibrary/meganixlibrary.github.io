---
title: "Nix-build"
source: "nixos-anywhere"
url: "https://github.com/nix-community/nixos-anywhere/blob/1216c610c2fe8e301d41bf6867b63d6ed1f96e4d/terraform/nix-build.md"
license: "MIT"
---

# Nix-build

Small helper module to run do build a flake attribute or attribute from a nix
file.

## Example

- See [install](install.md) or [nixos-rebuild](nixos-rebuild.md)

## Requirements

No requirements.

## Providers

| Name                                                            | Version |
| --------------------------------------------------------------- | ------- |
| external | n/a     |

## Modules

No modules.

## Resources

| Name                                                                                                                        | Type        |
| --------------------------------------------------------------------------------------------------------------------------- | ----------- |
| [external_external.nix-build](https://registry.terraform.io/providers/hashicorp/external/latest/docs/data-sources/external) | data source |

## Inputs

| Name | Description | Type | Default | Required |
| --- | --- | --- | --- | :---: |
| attribute | the attribute to build, can also be a flake | `string` | n/a | yes |
| debug_logging | Enable debug logging | `bool` | `false` | no |
| file | the nix file to evaluate, if not run in flake mode | `string` | `null` | no |
| nix_options | the options of nix | `map(string)` | `{}` | no |
| special_args | A map exposed as NixOS's `specialArgs` thru a file. | `any` | `{}` | no |

## Outputs

| Name                                                  | Description |
| ----------------------------------------------------- | ----------- |
| result | n/a         |
