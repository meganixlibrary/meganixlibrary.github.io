---
title: "Built-ins: currentSystem (string)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-currentSystem"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: currentSystem (string)

The value of the [`eval-system`](../../command-ref/conf-file/available-settings/eval-system.md) or else [`system`](../../command-ref/conf-file/available-settings/system.md) configuration option.

It can be used to set the `system` attribute for [`builtins.derivation`](../derivations.md) such that the resulting derivation can be built on the same system that evaluates the Nix expression:

```nix
 builtins.derivation {
   # ...
   system = builtins.currentSystem;
}
```

It can be overridden in order to create derivations for different system than the current one:

```console
$ nix-instantiate --system "mips64-linux" --eval --expr 'builtins.currentSystem'
"mips64-linux"
```

> **Note:** Not available in [pure evaluation mode](../../command-ref/conf-file/available-settings/pure-eval.md).
