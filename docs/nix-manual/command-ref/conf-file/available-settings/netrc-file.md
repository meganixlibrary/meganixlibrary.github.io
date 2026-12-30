---
title: "nix.conf: Available settings: netrc-file"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-netrc-file"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: netrc-file

If set to an absolute path to a `netrc` file, Nix uses the HTTP authentication credentials in this file when trying to download from a remote host through HTTP or HTTPS. Defaults to `$NIX_CONF_DIR/netrc`.

The `netrc` file consists of a list of accounts in the following format:

```
machine my-machine
login my-username
password my-password
```

For the exact syntax, see [the `curl` documentation](https://ec.haxx.se/usingcurl-netrc.html).

> **Note:** This must be an absolute path, and `~` is not resolved. For example, `~/.netrc` won't resolve to your home directory's `.netrc`.

**Default:** `/dummy/netrc`
