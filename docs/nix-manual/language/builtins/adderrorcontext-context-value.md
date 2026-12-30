---
title: "Built-ins: addErrorContext context value"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-addErrorContext"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: addErrorContext context value

Evaluate *context*, which can be coerced to a string, and append it to any error or stack traces displayed while evaluating *value*. Then return *value*.

This function is useful for providing helpful context in complex Nix expressions when the evaluation of *value* fails. The additional context is applied when evaluating *value* itself fails, not when attributes or elements of *value* are evaluated.

For example, the module system from nixpkgs uses this to show the relevant information about the options that were evaluating when an error occurs.

```nix-repl
nix-repl> addErrorContext "while evaluating foo" (throw "bar")
error:
       … while evaluating foo

       … while calling the 'throw' builtin
         at «string»:1:56:
            1| with builtins; addErrorContext "while evaluating foo" (throw "bar")
             |                                                        ^

       error: bar
```
