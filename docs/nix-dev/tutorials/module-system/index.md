---
title: "Module system"
source: "nix-dev"
url: "https://nix.dev/tutorials/module-system/index.html"
license: "CC-BY-SA-4.0"
---

# Module system

Much of the power in Nixpkgs and NixOS comes from the module system.

The module system is a Nix language library that enables you to

- Declare one attribute set using many separate Nix expressions.
- Imposes type constraints on values in that attribute set.
- Define values for the same attribute in different Nix expressions and merge these values automatically according to their type.

These Nix expressions are called modules and must have a particular structure.

In this tutorial series you'll learn

- What a module is and how to create one.
- What options are and how to declare them.
- How to express dependencies between modules.

## What do you need?

- Familiarity with data types and general programming concepts
- A [Nix installation](../../install-nix.md) to run the examples
- Intermediate proficiency in reading and writing the [Nix language](../nix-language.md)

## How long will it take?

This is a very long tutorial. Prepare for at least 3 hours of work.

**Lessons**

- [A basic module](a-basic-module/index.md)
- [Module system deep dive](deep-dive.md)
