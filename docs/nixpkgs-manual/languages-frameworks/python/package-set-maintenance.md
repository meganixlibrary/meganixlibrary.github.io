---
title: "Python: Package set maintenance"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#python-package-set-maintenance"
license: "MIT"
part_of: "languages-frameworks/python.md"
---

# Python: Package set maintenance

The whole Python package set has a lot of packages that do not see regular updates, because they either are a very fragile component in the Python ecosystem, like for example the `hypothesis` package, or packages that have no maintainer, so maintenance falls back to the package set maintainers.

## Updating packages in bulk

A tool to bulk-update numerous Python libraries is available in the repository at `maintainers/scripts/update-python-libraries`.

It can quickly update minor or major versions for all packages selected and create update commits, and supports the `fetchPypi`, `fetchurl` and `fetchFromGitHub` fetchers. When updating lots of packages that are hosted on GitHub, exporting a `GITHUB_API_TOKEN` is highly recommended.

Updating packages in bulk leads to lots of breakages, which is why a stabilization period on the `python-updates` branch is required.

If a package is fragile and often breaks during these bulks updates, it may be reasonable to set `passthru.skipBulkUpdate = true` in the derivation. This decision should not be made on a whim and should always be supported by a qualifying comment.

Once the branch is sufficiently stable it should normally be merged into the `staging` branch.

An exemplary call to update all python libraries between minor versions would be:

```ShellSession
$ maintainers/scripts/update-python-libraries --target minor --commit --use-pkgs-prefix pkgs/development/python-modules/**/default.nix
```
