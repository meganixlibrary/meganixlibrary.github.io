---
title: "Dict"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Dict"
license: "MIT"
updated: "2024-04-19"
revision: 12262
categories: ["Applications", "Networking"]
---

# Dict

The `dict` utility does network dictionary lookups from the command-line, it is part of the `dictd` software distribution.

## Setup

Add \`dict\` to your list of packages in `/etc/nixos/configuration.nix`:

`/etc/nixos/configuration.nix`
```nix
{
  environment = {
    etc."dict.conf".text = "server dict.org";
    systemPackages = with pkgs; [ dict ];
  };
}
```

and rebuild your system.

## Usage

To lookup a word, run, for example:

```bash
dict snowflake
```

## See Also

- [The `dictd` software suite](https://directory.fsf.org/wiki/Dictd)
- [The `dict.org` web dictionary lookup tool](http://dict.org/bin/Dict)
