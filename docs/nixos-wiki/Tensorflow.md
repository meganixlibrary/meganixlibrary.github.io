---
title: "Tensorflow"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Tensorflow"
license: "MIT"
updated: "2024-08-25"
revision: 16946
categories: ["Python"]
---

# Tensorflow

[TensorFlow](https://www.tensorflow.org/) is a free and open-source software library for machine learning and artificial intelligence.

## Tensorflow

#### Quick shell

```
nix-shell --arg config '{ cudaSupport = true; allowUnfree = true; }' -p 'python3.withPackages (ps: [ ps.tensorflow ])'
```

This starts a shell with tensorflow and it has GPU support.

#### Shell config

A basic shell config would look something like this:

```
# shell.nix
 { pkgs ? import <nixpkgs> {}, config ? {} }:
 let
   pythonPackages = pkgs.python3.withPackages (ps: [ ps.tensorflow ]);
 in
 pkgs.mkShell {
   name = "tf";
   buildInputs = [
     (pythonPackages)
   ];
   shellHook = ''
     export PYTHONPATH="${pythonPackages}:${PYTHONPATH:-}"
   '';
 }
```

To make this configuration work, edit `~/.config/nxpkgs/config.nix`:

```
# ~/.config/nxpkgs/config.nix
 { cudaSupport = true; allowUnfree = true;  }
```
