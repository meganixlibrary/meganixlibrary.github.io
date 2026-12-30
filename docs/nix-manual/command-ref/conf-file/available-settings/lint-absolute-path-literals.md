---
title: "nix.conf: Available settings: lint-absolute-path-literals"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-lint-absolute-path-literals"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: lint-absolute-path-literals

Controls handling of absolute path literals (paths starting with `/`) and home path literals (paths starting with `~/`).

- `ignore`: Ignore without warning (default)
- `warn`: Emit a warning about non-portability
- `fatal`: Treat as a parse error

It is true that some files are more difficult to reference with relative paths, because they would require lots of `../../..` upward traversing to reach them. But firstly, it is probably not a good idea to reference these files --- such paths often make Nix expressions less portable and reproducible, as they depend on the file system layout of the machine evaluating the expression.

Secondly, with [pure evaluation mode](pure-eval.md), most such files are prohibited to access anyway, whether by absolute or relative paths. In that case, enabling this lint in fatal mode is less disruptive, because the paths pure eval allows are usually not the ones that would be ergonomically expressed with absolute paths anyway.

**Default:** `ignore`
