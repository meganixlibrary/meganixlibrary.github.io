---
title: "networking.networkmanager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.networkmanager"
license: "MIT"
options: 33
---

# networking.networkmanager

## `networking.networkmanager.enable`

Whether to use NetworkManager to obtain an IP address and other configuration for all network interfaces that are not manually configured. If enabled, a group `networkmanager` will be created. Add all users that should have permission to change network settings to this group.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.package`

The networkmanager package to use.

**Type:** `package`

**Default:**

```nix
pkgs.networkmanager
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.appendNameservers`

A list of name servers that should be appended to the ones configured in NetworkManager or received by DHCP.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.connectionConfig`

Configuration for the \[connection\] section of NetworkManager.conf. Refer to <https://networkmanager.dev/docs/api/latest/NetworkManager.conf.html#id-1.2.3.11> or `NetworkManager.conf(5)` for more information.

**Type:** `attribute set of (null or boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.dhcp`

Which program (or internal library) should be used for DHCP.

**Type:** `one of "dhcpcd", "internal"`

**Default:**

```nix
"internal"
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.dispatcherScripts`

A list of scripts which will be executed in response to network events.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ {
  source = pkgs.writeText "upHook" ''
    if [ "$2" != "up" ]; then
      logger "exit: event $2 != up"
      exit
    fi

    # coreutils and iproute are in PATH too
    logger "Device $DEVICE_IFACE coming up"
  '';
  type = "basic";
} ]
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.dispatcherScripts.*.source`

Path to the hook script.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.dispatcherScripts.*.type`

Dispatcher hook type. Look up the hooks described at <https://networkmanager.dev/docs/api/latest/NetworkManager-dispatcher.html> and choose the type depending on the output folder. You should then filter the event type (e.g., "up"/"down") from within your script.

**Type:** `one of "basic", "pre-down", "pre-up"`

**Default:**

```nix
"basic"
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.dns`

Set the DNS (`resolv.conf`) processing mode.

A description of these modes can be found in the main section of <https://networkmanager.dev/docs/api/latest/NetworkManager.conf.html> or in `NetworkManager.conf(5)`.

**Type:** `one of "default", "dnsmasq", "systemd-resolved", "none"`

**Default:**

```nix
"default"
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.ensureProfiles.environmentFiles`

Files to load as environment file. Environment variables from this file will be substituted into the static configuration file using [envsubst](https://github.com/a8m/envsubst).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/network-manager.env"
]
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.ensureProfiles.profiles`

Declaratively define NetworkManager profiles. You can find information about the generated file format [here](https://networkmanager.dev/docs/api/latest/nm-settings-keyfile.html) and [here](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_networking/assembly_networkmanager-connection-profiles-in-keyfile-format_configuring-and-managing-networking). You current profiles which are most likely stored in `/etc/NetworkManager/system-connections` and there is [a tool](https://github.com/janik-haag/nm2nix) to convert them to the needed nix code. If you add a new ad-hoc connection via a GUI or nmtui or anything similar it should just work together with the declarative ones. And if you edit a declarative profile NetworkManager will move it to the persistent storage and treat it like a ad-hoc one, but there will be two profiles as soon as the systemd unit from this option runs again which can be confusing since NetworkManager tools will start displaying two profiles with the same name and probably a bit different settings depending on what you edited. A profile won't be deleted even if it's removed from the config until the system reboots because that's when NetworkManager clears it's temp directory. If `networking.resolvconf.enable` is true, attributes affecting the name resolution (such as `ignore-auto-dns`) may not end up changing `/etc/resolv.conf` as expected when other name services (for example `networking.dhcpcd`) are enabled. Run `resolvconf -l` in the terminal to see what each service produces.

**Type:** `attribute set of (open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  home-wifi = {
    connection = {
      id = "home-wifi";
      permissions = "";
      type = "wifi";
    };
    ipv4 = {
      dns-search = "";
      method = "auto";
    };
    ipv6 = {
      addr-gen-mode = "stable-privacy";
      dns-search = "";
      method = "auto";
    };
    wifi = {
      mac-address-blacklist = "";
      mode = "infrastructure";
      ssid = "Home Wi-Fi";
    };
    wifi-security = {
      auth-alg = "open";
      key-mgmt = "wpa-psk";
      psk = "$HOME_WIFI_PASSWORD";
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.ensureProfiles.profiles.<name>.connection.id`

This is the name that will be displayed by NetworkManager and GUIs.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.ensureProfiles.profiles.<name>.connection.type`

The connection type defines the connection kind, like vpn, wireguard, gsm, wifi and more.

**Type:** `string`

**Example:**

```nix
"vpn"
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.ensureProfiles.secrets.package`

The nm-file-secret-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nm-file-secret-agent
```

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ensureProfiles.secrets.entries`

A list of secrets to provide to NetworkManager by reading their values from configured files.

Note that NetworkManager should be configured to read secrets from a secret agent. This can be done for example through the `networking.networkmanager.ensureProfiles.profiles` options.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    file = "/root/wireguard_key";
    key = "private-key";
    matchId = "My WireGuard VPN";
    matchSetting = "wireguard";
    matchType = "wireguard";
  }
]
```

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ensureProfiles.secrets.entries.*.file`

file from which the secret value is read

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ensureProfiles.secrets.entries.*.key`

key in the setting section for which this entry provides a value

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ensureProfiles.secrets.entries.*.matchId`

connection id used by NetworkManager. Often displayed as name in GUIs.

NetworkManager describes this as a human readable unique identifier for the connection, like "Work Wi-Fi" or "T-Mobile 3G".

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"wifi1"
```

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ensureProfiles.secrets.entries.*.matchIface`

interface name of the NetworkManager connection

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ensureProfiles.secrets.entries.*.matchSetting`

name of the setting section for which secrets are requested

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ensureProfiles.secrets.entries.*.matchType`

NetworkManager connection type

The NetworkManager configuration settings reference roughly corresponds to connection types. More might be available on your system depending on the installed plugins.

<https://networkmanager.dev/docs/api/latest/ch01.html>

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"wireguard"
```

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ensureProfiles.secrets.entries.*.matchUuid`

UUID of the connection profile

UUIDs are assigned once on connection creation and should never change as long as the connection still applies to the same network.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"669ea4c9-4cb3-4901-ab52-f9606590976e"
```

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ensureProfiles.secrets.entries.*.trim`

whether leading and trailing whitespace should be stripped from the files content before being passed to NetworkManager

**Type:** `null or boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nm-file-secret-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nm-file-secret-agent.nix)

## `networking.networkmanager.ethernet.macAddress`

Set the MAC address of the interface.

- `"XX:XX:XX:XX:XX:XX"`: MAC address of the interface
- `"permanent"`: Use the permanent MAC address of the device
- `"preserve"`: Don’t change the MAC address of the device upon activation
- `"random"`: Generate a randomized value upon each connect
- `"stable"`: Generate a stable, hashed MAC address

**Type:** `string or one of "permanent", "preserve", "random", "stable"`

**Default:**

```nix
"preserve"
```

**Example:**

```nix
"00:11:22:33:44:55"
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.insertNameservers`

A list of name servers that should be inserted before the ones configured in NetworkManager or received by DHCP.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.logLevel`

Set the default logging verbosity level.

**Type:** `one of "OFF", "ERR", "WARN", "INFO", "DEBUG", "TRACE"`

**Default:**

```nix
"WARN"
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.plugins`

List of plugin packages to install.

See <https://search.nixos.org/packages?query=networkmanager-> for available plugin packages. and <https://networkmanager.dev/docs/vpn/> for an overview over builtin and external plugins and their support status.

**Type:** `list of NetworkManager plugin package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [
  networkmanager-iodine
  networkmanager-libreswan
  networkmanager-l2tp
  networkmanager-openconnect
  networkmanager-openvpn
  networkmanager-sstp
  networkmanager-strongswan
]
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.settings`

Configuration added to the generated NetworkManager.conf, note that you can overwrite settings with this. Refer to <https://networkmanager.dev/docs/api/latest/NetworkManager.conf.html> or `NetworkManager.conf(5)` for more information.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.unmanaged`

List of interfaces that will not be managed by NetworkManager. Interface name can be specified here, but if you need more fidelity, refer to <https://networkmanager.dev/docs/api/latest/NetworkManager.conf.html#device-spec> or the "Device List Format" Appendix of `NetworkManager.conf(5)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.wifi.backend`

Specify the Wi-Fi backend used for the device. Currently supported are `wpa_supplicant` or `iwd` (experimental).

**Type:** `one of "wpa_supplicant", "iwd"`

**Default:**

```nix
"wpa_supplicant"
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.wifi.macAddress`

Set the MAC address of the interface.

- `"XX:XX:XX:XX:XX:XX"`: MAC address of the interface
- `"permanent"`: Use the permanent MAC address of the device
- `"preserve"`: Don’t change the MAC address of the device upon activation
- `"random"`: Generate a randomized value upon each connect
- `"stable"`: Generate a stable, hashed MAC address
- `"stable-ssid"`: Generate a stable MAC addressed based on Wi-Fi network

**Type:** `string or one of "permanent", "preserve", "random", "stable", "stable-ssid"`

**Default:**

```nix
"preserve"
```

**Example:**

```nix
"00:11:22:33:44:55"
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.wifi.powersave`

Whether to enable Wi-Fi power saving.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)

## `networking.networkmanager.wifi.scanRandMacAddress`

Whether to enable MAC address randomization of a Wi-Fi device during scanning.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/networkmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/networkmanager.nix)
