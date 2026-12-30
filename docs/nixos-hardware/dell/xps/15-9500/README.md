---
title: "Dell XPS 15 9500"
source: "nixos-hardware"
url: "https://github.com/NixOS/nixos-hardware/blob/d53962be76d4a0852b24401eb6c65904cfb3b7fb/dell/xps/15-9500/README.wiki"
license: "CC0-1.0"
---

# Dell XPS 15 9500

## Tested Hardware

- CPU: Intel(R) Core(TM) i7-10875H CPU @ 2.30GHz
- RAM: 64 GB
- HDD: 1 TiB SSD
- Screen: 15" 4k (3840✕2160)
- Graphics: NVIDIA Corporation TU117M [GeForce GTX 1650 Ti Mobile], with Intel Graphics too.
- Input: Touchscreen and trackpad.

## Notes

Also tested with Dell WD19TB Thunderbolt Dock.

## NVIDIA Offload

In order to run a program on the NVIDIA gpu, you can use the `nvidia-offload` function, for example:

```
nvidia-offload `nix-shell -p glxinfo --run 'glxgears'`
```

This is a short bash script that sets the proper environment variables and calls your command.
