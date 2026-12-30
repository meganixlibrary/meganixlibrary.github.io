---
title: "Built-ins: warn e1 e2"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-warn"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: warn e1 e2

Evaluate *e1*, which must be a string, and print it on standard error as a warning. Then return *e2*. This function is useful for non-critical situations where attention is advisable.

If the [`debugger-on-trace`](../../command-ref/conf-file/available-settings/debugger-on-trace.md) or [`debugger-on-warn`](../../command-ref/conf-file/available-settings/debugger-on-warn.md) option is set to `true` and the `--debugger` flag is given, the interactive debugger will be started when `warn` is called (like [`break`](break-v.md)).

If the [`abort-on-warn`](../../command-ref/conf-file/available-settings/abort-on-warn.md) option is set, the evaluation is aborted after the warning is printed. This is useful to reveal the stack trace of the warning, when the context is non-interactive and a debugger can not be launched.
