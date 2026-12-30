---
title: "Built-ins: fetchurl arg"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-fetchurl"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: fetchurl arg

Download the specified URL and return the path of the downloaded file. `arg` can be either a string denoting the URL, or an attribute set with the following attributes:

- `url`

  The URL of the file to download.

- `name` (default: the last path component of the URL)

  A name for the file in the store. This can be useful if the URL has any characters that are invalid for the store.

Not available in [restricted evaluation mode](../../command-ref/conf-file/available-settings/restrict-eval.md).
