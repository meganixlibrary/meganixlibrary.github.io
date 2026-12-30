---
title: "nix.conf: Available settings: debugger-on-trace"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-debugger-on-trace"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: debugger-on-trace

If set to true and the `--debugger` flag is given, the following functions enter the debugger like [`builtins.break`](../../../language/builtins/break-v.md):

- [`builtins.trace`](../../../language/builtins/trace-e1-e2.md)
- [`builtins.traceVerbose`](../../../language/builtins/traceverbose-e1-e2.md) if [`trace-verbose`](trace-verbose.md) is set to true.
- [`builtins.warn`](../../../language/builtins/warn-e1-e2.md)

This is useful for debugging warnings in third-party Nix code.

**Default:** `false`
