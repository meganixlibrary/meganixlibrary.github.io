---
title: "nix.conf: Available settings: debugger-on-warn"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-debugger-on-warn"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: debugger-on-warn

If set to true and the `--debugger` flag is given, [`builtins.warn`](../../../language/builtins/warn-e1-e2.md) will enter the debugger like [`builtins.break`](../../../language/builtins/break-v.md).

This is useful for debugging warnings in third-party Nix code.

Use [`debugger-on-trace`](debugger-on-trace.md) to also enter the debugger on legacy warnings that are logged with [`builtins.trace`](../../../language/builtins/trace-e1-e2.md).

**Default:** `false`
