---
title: "nix.conf: Available settings: allow-unsafe-native-code-during-evaluation"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-allow-unsafe-native-code-during-evaluation"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: allow-unsafe-native-code-during-evaluation

Enable built-in functions that allow executing native code.

In particular, this adds:

- `builtins.importNative` *path* *symbol*

  Opens dynamic shared object (DSO) at *path*, loads the function with the symbol name *symbol* from it and runs it. The loaded function must have the following signature:

  ```cpp
  extern "C" typedef void (*ValueInitialiser) (EvalState & state, Value & v);
  ```

  The [Nix C++ API documentation](../../../development/documentation.md#api-documentation) has more details on evaluator internals.

- `builtins.exec` *arguments*

  Execute a program, where *arguments* are specified as a list of strings, and parse its output as a Nix expression.

**Default:** `false`
