---
title: "SecureW2 JoinNow"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/SecureW2_JoinNow"
license: "MIT"
updated: "2026-11-04"
revision: 35318
categories: ["Networking"]
---

# SecureW2 JoinNow

JoinNow is an application (product) from the SecureW2 company to join enterprise networks (like [eduroam](Eduroam.md)[^1]) easily form various operating systems.[^2]

## `SecureW2_JoinNow.run`

To run the SecureW2_JoinNow.run script, you require a [Shell.nix](Development_environment_with_nix-shell.md) which uses buildFHSEnv to create an FHS-compliant file system.

Save the following code into a shell.nix file alongside the SecureW2 script and run `nix-shell` to start the script:

```nix
{
  pkgs ? import <nixpkgs> { },
}:
(pkgs.buildFHSEnv {
  name = "securew2-fhsenv";
  targetPkgs =
    pkgs:
    (with pkgs; [
      (python3.withPackages (ps: [ ps.dbus-python ])) # Run embedded Python code
      coreutils # Needs uname to identify architecture
      gnutar # Needed to extract emebedded archive
      libx11 # for GUI
      openssl # Required during Python import
      simple-tpm-pk11 # Unknown use
      which # Used by shell script to find programs
      xdg-utils # Used by Python script to open links
      xwininfo # Unknown use
    ]);
  runScript = ./SecureW2_JoinNow.run;
}).env
```

Additionally, you may need to set `networking.wireless.enableHardening = false` in your configuration.

## References

[^1]: <https://www.securew2.com/solutions/eduroam>
[^2]: <https://www.securew2.com/multios>
