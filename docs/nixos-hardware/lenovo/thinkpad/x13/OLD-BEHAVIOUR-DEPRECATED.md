---
title: "Thinkpad X13 Deprecations"
source: "nixos-hardware"
url: "https://github.com/NixOS/nixos-hardware/blob/d53962be76d4a0852b24401eb6c65904cfb3b7fb/lenovo/thinkpad/x13/OLD-BEHAVIOUR-DEPRECATED.md"
license: "CC0-1.0"
---

# Thinkpad X13 Deprecations

## Overview

The X13 has multiple variants. Originally, the configs only supported Intel
hardware.

## How to update

If you previously imported the module under `lenovo/thinkpad/x13`, you can now
import `lenovo/thinkpad/x13/intel` instead. Users with the AMD variant should
import `lenovo/thinkpad/x13/amd`.
