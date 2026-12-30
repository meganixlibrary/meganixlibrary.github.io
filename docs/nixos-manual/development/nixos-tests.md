---
title: "NixOS Tests"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#sec-nixos-tests"
license: "MIT"
---

# NixOS Tests

When you add some feature to NixOS, you should write a test for it. NixOS tests are kept in the directory `nixos/tests`, and are executed (using Nix) by a testing framework that automatically starts one or more virtual machines containing the NixOS system(s) required for the test.

## Contents

- [Writing Tests](writing-nixos-tests.md)
- [Running Tests](running-nixos-tests.md)
- [Running Tests interactively](running-nixos-tests-interactively.md)
- [Linking NixOS tests to packages](linking-nixos-tests-to-packages.md)
- [Testing Hardware Features](testing-hardware-features.md)
