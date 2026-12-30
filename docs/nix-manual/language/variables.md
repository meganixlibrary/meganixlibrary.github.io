---
title: "Variables"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/variables.html"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Syntax and semantics > Variables"
---

# Variables

A *variable* is an [identifier](identifiers.md) used as an expression.

> **Syntax**
>
> *expression* → *identifier*

A variable must have the same name as a definition in the [scope](scope.md) that encloses it. The value of a variable is the value of the corresponding expression in the enclosing scope.
