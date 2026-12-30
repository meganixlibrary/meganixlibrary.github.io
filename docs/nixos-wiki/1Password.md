---
title: "1Password"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/1Password"
license: "MIT"
updated: "2026-12-18"
revision: 35932
categories: ["Applications"]
---

# 1Password

[1Password](https://1password.com/) is a password manager.

## NixOS

### Installation

If you're using [NixOS](NixOS.md), you can enable 1Password and its GUI with:

`/etc/nixos/configuration.nix`
```nix
{
  lib,
  ...
}:

{
  # Enable the unfree 1Password packages
  nixpkgs.config.allowUnfreePredicate =
    pkg:
    builtins.elem (lib.getName pkg) [
      "1password-cli"
      "1password-gui"
      "1password"
    ];
  # Alternatively, you could also just allow all unfree packages
  # nixpkgs.config.allowUnfree = true;

  programs._1password.enable = true;
  programs._1password-gui = {
    enable = true;
    # Certain features, including CLI integration and system authentication support,
    # require enabling PolKit integration on some desktop environments (e.g. Plasma).
    polkitPolicyOwners = [ "yourUsernameHere" ];
  };
}
```

### Unlocking browser extensions

> **Warning:** This only works for browsers installed through [NixOS](NixOS.md). Browsers installed through [Flatpak](Flatpak.md) are not supported.

The 1Password desktop app can unlock the 1Password browser extension using [native messaging](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/Native_messaging). Once you unlock 1Password (for example, from the tray icon), the extension in each supported browser is unlocked as well.

This works automatically for [Firefox](Firefox.md), Chrome and Brave. Other browsers, such as [Vivaldi](Vivaldi.md) or LibreWolf, may stay locked when you unlock 1Password. If this happens, run `ps -ef` while the browser is open to find the name of its process (for example, `vivaldi-bin` for Vivaldi or `librewolf` for LibreWolf). Then add that name to 1Password's list of allowed browsers, as described below for your NixOS release.

#### NixOS 26.11 and later

Add the name to the `programs._1password-gui.customAllowedBrowsers` option:

```nix
{
  programs._1password-gui.customAllowedBrowsers = [ "vivaldi-bin" "librewolf" ];
}
```

#### Before NixOS 26.11

Add the name to `/etc/1password/custom_allowed_browsers`, one name per line:

```nix
{
  environment.etc = {
    "1password/custom_allowed_browsers" = {
      text = ''
        vivaldi-bin
        librewolf
      '';
      mode = "0755";
    };
  };
}
```

### Unlocking with System Authentication

1Password allows [unlocking with system authentication](https://support.1password.com/system-authentication-linux/). This means fingerprints or login passwords may be used in addition to the master password. This must be enabled under the Security preferences tab of 1Password as outlined in the 1Password documentation, but also requires a few other system tools to work.

For the graphical authentication prompt to work, a user [Polkit authentication agent](Polkit.md#authentication-agents) must be started. The authentication agent may automatically be started under Gnome, KDE, or other DE at login, but may need to be explicitly enabled for other window managers.

For fingerprint unlocking to work, [fingerprint scanning](Fingerprint_scanner.md) to be enabled and allowed for typical system authentication.

## Home Manager

> **Warning:** Non-[NixOS](NixOS.md) installs [will not link with browser extensions or system authentication](https://www.1password.community/discussions/1password/sandboxed-application-cant-communicate-with-browser-extension/91984/replies/92015)

### Installation

Add the following to your [Home Manager](Home_Manager.md) configuration:

```nix
{
  pkgs,
  ...
}:

{
  home.packages = [
    pkgs._1password
    pkgs._1password-gui
  ];
}
```

### SSH key management

1Password [can manage SSH keys](https://developer.1password.com/docs/ssh/).

#### Configuring SSH

If 1Password manages your [SSH](SSH.md) keys and you use [Home Manager](Home_Manager.md), you may also configure your `~/.ssh/config` file using Nix:

> **Note:** In order to start the 1Password SSH agent, you must open the 1Password settings, go to the Developer section and check the checkbox "Use the SSH agent".

```nix
{
  config,
  pkgs,
  ...
}:

let
  onePassPath =
    if pkgs.stdenv.isDarwin then
      "${config.home.homeDirectory}/Library/Group Containers/2BUA8C4S2C.com.1password/t/agent.sock"
    else
      "${config.home.homeDirectory}/.1password/agent.sock";
in
{
  home.sessionVariables.SSH_AUTH_SOCK = onePassPath;

  # or, alternatively, set it in `.ssh/config` which has higher precedence:
  programs.ssh = {
    enable = true;
    extraConfig = ''
      Host *
          IdentityAgent ${onePassPath}
    '';
  };
}
```

#### Configuring Git

You can enable [Git](Git.md)'s [SSH](SSH.md) signing with [Home Manager](Home_Manager.md):

```nix
{
  lib,
  pkgs,
  ...
}:
{
  programs.git = {
    enable = true;
    settings = {
      gpg = {
        format = "ssh";
      };
      "gpg \"ssh\"" = {
        program = "${lib.getExe' pkgs._1password-gui "op-ssh-sign"}";
      };
      commit = {
        gpgsign = true;
      };

      user = {
        signingKey = "...";
      };
    };
  };
}
```
