---
title: "NixOS-WSL"
source: "nixos-wsl"
url: "https://github.com/nix-community/NixOS-WSL/blob/bd3c54998610e86ff6531b879fb8d70b6cfda271/docs/src/README.md"
license: "Apache-2.0"
---

# NixOS-WSL

Modules for running NixOS on the Windows Subsystem for Linux

[Documentation is available here](https://nix-community.github.io/NixOS-WSL)

## Quick Start

Run the following from powershell:

1. Enable WSL if you haven't done already:

  - ```powershell
    wsl --install --no-distribution
    ```

2. Download `nixos.wsl` from [the latest release](https://github.com/nix-community/NixOS-WSL/releases/latest).

3. Double-click the file you just downloaded (requires WSL >= 2.4.4)

4. You can now run NixOS:

- ```powershell
  wsl -d NixOS
  ```

For more detailed instructions, [refer to the documentation](https://nix-community.github.io/NixOS-WSL/install.html).

## License

Apache License, Version 2.0. See `LICENSE` or <http://www.apache.org/licenses/LICENSE-2.0.html> for details.
