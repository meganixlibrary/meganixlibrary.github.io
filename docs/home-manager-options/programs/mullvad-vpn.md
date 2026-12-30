---
title: "programs.mullvad-vpn"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mullvad-vpn.html"
license: "MIT"
options: 3
---

# programs.mullvad-vpn

## `programs.mullvad-vpn.enable`

Whether to enable Mullvad VPN.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mullvad-vpn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mullvad-vpn.nix)

## `programs.mullvad-vpn.package`

The mullvad-vpn package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.mullvad-vpn
```

**Declared in:** [home-manager/modules/programs/mullvad-vpn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mullvad-vpn.nix)

## `programs.mullvad-vpn.settings`

Written to `XDG_CONFIG_HOME/Mullvad VPN/gui_settings.json` or `~/Library/Application Support/Mullvad VPN/gui_settings.json`. See <https://github.com/mullvad/mullvadvpn-app/blob/main/desktop/packages/mullvad-vpn/src/main/gui-settings.ts> for options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  animateMap = true;
  autoConnect = false;
  browsedForSplitTunnelingApplications = [ ];
  changelogDisplayedForVersion = "";
  enableSystemNotifications = true;
  monochromaticIcon = false;
  preferredLocale = "system";
  startMinimized = false;
  unpinnedWindow = true;
  updateDismissedForVersion = "";
}
```

**Declared in:** [home-manager/modules/programs/mullvad-vpn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mullvad-vpn.nix)
