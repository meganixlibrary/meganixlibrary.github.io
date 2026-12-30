---
title: "nix.conf: Available settings: abort-on-warn"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-abort-on-warn"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: abort-on-warn

If set to true, [`builtins.warn`](../../../language/builtins/warn-e1-e2.md) throws an error when logging a warning.

This will give you a stack trace that leads to the location of the warning.

This is useful for finding information about warnings in third-party Nix code when you can not start the interactive debugger, such as when Nix is called from a non-interactive script. See [`debugger-on-warn`](debugger-on-warn.md).

Currently, a stack trace can only be produced when the debugger is enabled, or when evaluation is aborted.

This option can be enabled by setting `NIX_ABORT_ON_WARN=1` in the environment.

**Default:** `false`
