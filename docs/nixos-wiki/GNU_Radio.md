---
title: "GNU Radio"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/GNU_Radio"
license: "MIT"
updated: "2024-04-19"
revision: 12205
categories: ["Applications"]
---

# GNU Radio

[GNU Radio](https://www.gnuradio.org/) is a free and opensource Software Defined Radio platform. NixOS supports currently maintained versions 3.10, 3.9, 3.8.

```nix
{
  environment.systemPackages = with pkgs; [
    (gnuradio3_8.override {
      extraPackages = with gnuradio3_8Packages; [
        osmosdr
        limesdr
      ];
      extraPythonPackages = with gnuradio3_8.python.pkgs; [
        numpy
      ];
    })
  ];
}
```

To directly run generated Python programs, you can use `gnuradio.pythonEnv`. For example:

```bash
$ nix-shell -p '(gnuradio.override { extraPackages = [ gnuradioPackages.osmosdr ]; }).pythonEnv' qt5.qtwayland
[nix-shell:~]$ ./default.py
```
