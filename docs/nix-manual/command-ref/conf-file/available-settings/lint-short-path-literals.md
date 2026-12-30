---
title: "nix.conf: Available settings: lint-short-path-literals"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-lint-short-path-literals"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: lint-short-path-literals

Controls handling of relative path literals that don't start with `./` or `../`.

- `ignore`: Ignore without warning (default)
- `warn`: Emit a warning suggesting to use `./` prefix
- `fatal`: Treat as a parse error

For example, with this setting set to `warn` or `fatal`, `foo/bar` would suggest using `./foo/bar` instead.

This is useful for improving code readability and making path literals more explicit.

**Default:** `ignore`
