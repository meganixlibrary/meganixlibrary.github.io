---
title: "Built-ins: floor number"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-floor"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: floor number

Rounds and converts *number* to the next lower NixInt value if possible, i.e. `floor *number* <= *number*` and `*number* - floor *number* < 1`.

An evaluation error is thrown, if there exists no such NixInt value `floor *number*`. Due to bugs in previous Nix versions an evaluation error might be thrown, if the datatype of *number* is a NixInt and if `*number* < -9007199254740992` or `*number* > 9007199254740992`.

If the datatype of *number* is neither a NixInt (signed 64-bit integer) nor a NixFloat (IEEE-754 double-precision floating-point number), an evaluation error will be thrown.
