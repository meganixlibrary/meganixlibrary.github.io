---
title: "nix.conf: Available settings: lint-url-literals"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-lint-url-literals"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: lint-url-literals

Controls handling of unquoted URLs as part of the Nix language syntax. The Nix language allows for URL literals, like so:

```
$ nix repl
nix-repl> http://foo
"http://foo"
```

Setting this to `warn` or `fatal` will cause the Nix parser to warn or throw an error when encountering a URL literal:

```
$ nix repl --lint-url-literals fatal
nix-repl> http://foo
error: URL literal 'http://foo' is deprecated
       at «string»:1:1:

            1| http://foo
             | ^
```

Unquoted URLs are being deprecated and their usage is discouraged.

The reason is that, as opposed to path literals, URLs have no special properties that distinguish them from regular strings, URLs containing query parameters have to be quoted anyway, and unquoted URLs may confuse external tooling.

**Default:** `ignore`
