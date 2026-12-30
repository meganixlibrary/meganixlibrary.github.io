---
title: "Built-ins: scopedImport scope path"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-scopedImport"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: scopedImport scope path

Load, parse, and return the Nix expression in the file *path*, with the attributes from *scope* available as variables in the lexical scope of the imported file.

This function is similar to [`import`](import-path.md), but allows you to provide additional variables that will be available in the scope of the imported expression. The *scope* argument must be an attribute set; each attribute becomes a variable available in the imported file. Built-in functions and values remain accessible unless shadowed by *scope* attributes.

> **Note:** Variables from *scope* shadow built-ins with the same name, allowing you to override built-ins for the imported expression.

> **Note:** Unlike [`import`](import-path.md), `scopedImport` does not memoize evaluation results. While the parsing result may be reused, each call produces a distinct value. This is observable through performance and side effects such as [`builtins.trace`](trace-e1-e2.md).

The *path* argument must meet the same criteria as an [interpolated expression](../string-interpolation.md#interpolated-expression).

If *path* is a directory, the file `default.nix` in that directory is used if it exists.

> **Example**
>
> Create a file `greet.nix`:
>
> ```nix
> # greet.nix
> "${greeting}, ${name}!"
> ```
>
> Import it with additional variables in scope:
>
> ```nix
> scopedImport { greeting = "Hello"; name = "World"; } ./greet.nix
> ```
>
> ```
> "Hello, World!"
> ```

Evaluation aborts if the file doesn't exist or contains an invalid Nix expression.
