---
title: "nix.conf: Available settings: restrict-eval"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-restrict-eval"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: restrict-eval

If set to `true`, the Nix evaluator doesn't allow access to any files outside of [`builtins.nixPath`](../../../language/builtins/nixpath-list.md), or to URIs outside of [`allowed-uris`](allowed-uris.md).

**Default:** `false`
