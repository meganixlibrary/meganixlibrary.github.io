---
title: "Built-ins: trace e1 e2"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-trace"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: trace e1 e2

Evaluate *e1* and print its abstract syntax representation on standard error. Then return *e2*. This function is useful for debugging.

If the [`debugger-on-trace`](../../command-ref/conf-file/available-settings/debugger-on-trace.md) option is set to `true` and the `--debugger` flag is given, the interactive debugger is started when `trace` is called (like [`break`](break-v.md)).
