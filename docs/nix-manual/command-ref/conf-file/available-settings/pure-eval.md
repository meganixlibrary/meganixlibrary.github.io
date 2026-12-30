---
title: "nix.conf: Available settings: pure-eval"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-pure-eval"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: pure-eval

Pure evaluation mode ensures that the result of Nix expressions is fully determined by explicitly declared inputs, and not influenced by external state:

- Restrict file system and network access to files specified by cryptographic hash
- Disable impure constants:
  - [`builtins.currentSystem`](../../../language/builtins/currentsystem-string.md)
  - [`builtins.currentTime`](../../../language/builtins/currenttime-integer.md)
  - [`builtins.nixPath`](../../../language/builtins/nixpath-list.md)
  - [`builtins.storePath`](../../../language/builtins/storepath-path.md)

**Default:** `false`
