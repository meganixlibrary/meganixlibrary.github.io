---
title: "services.avahi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.avahi"
license: "MIT"
options: 27
---

# services.avahi

## `services.avahi.enable`

Whether to run the Avahi daemon, which allows Avahi clients to use Avahi's service discovery facilities and also allows the local machine to advertise its presence and services (through the mDNS responder implemented by `avahi-daemon`).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.package`

The avahi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.avahi
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.debug`

Whether to enable debug logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.extraConfig`

Extra config to append to avahi-daemon.conf.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.extraServiceFiles`

Specify custom service definitions which are placed in the avahi service directory. See the `avahi.service(5)` manpage for detailed information.

**Type:** `attribute set of (string or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ssh = "${pkgs.avahi}/etc/avahi/services/ssh.service";
  smb = ''
    <?xml version="1.0" standalone='no'?><!--*-nxml-*-->
    <!DOCTYPE service-group SYSTEM "avahi-service.dtd">
    <service-group>
      <name replace-wildcards="yes">%h</name>
      <service>
        <type>_smb._tcp</type>
        <port>445</port>
      </service>
    </service-group>
  '';
}
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.nssmdns4`

Whether to enable the mDNS NSS (Name Service Switch) plug-in for IPv4. Enabling it allows applications to resolve names in the `.local` domain by transparently querying the Avahi daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.nssmdns6`

Whether to enable the mDNS NSS (Name Service Switch) plug-in for IPv6. Enabling it allows applications to resolve names in the `.local` domain by transparently querying the Avahi daemon.

> **Note:** Due to the fact that most mDNS responders only register local IPv4 addresses, most user want to leave this option disabled to avoid long timeouts when applications first resolve the none existing IPv6 address.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.nssmdnsFull`

Whether to enable the full mDNS NSS (Name Service Switch) plug-in.

By default, only the minimal module is enabled. The minimal module will only resolve `.local` domains and only perform reverse hostname lookups for `169.254.0.0/16`. The full module will use mDNS to resolve any domain allowed by [`/etc/mdns.allow`](https://github.com/avahi/nss-mdns/tree/master#etcmdnsallow) and will perform reverse hostname lookups for any IP address.

> **Note:** Enabling this option will introduce a 5 second delay to failed reverse hostname lookups. For example, this will often add a 5 second delay to ping.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.openFirewall`

Whether to open the firewall for UDP port 5353. Disabling this setting also disables discovering of network devices.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings`

Configuration for `avahi-daemon.conf` as a Nix attribute set. See `avahi-daemon.conf(5)` for available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.publish.disable-publishing`

Whether to disable publishing in general.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.publish.disable-user-service-publishing`

Whether to disable publishing user services.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.publish.publish-addresses`

Whether to register mDNS address records for all local IP addresses.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.publish.publish-domain`

Whether to announce the locally used domain name for browsing by other hosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.publish.publish-hinfo`

Whether to register a mDNS HINFO record which contains information about the local operating system and CPU.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.publish.publish-workstation`

Whether to register a service of type "\_workstation.\_tcp" on the local LAN.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.reflector.enable-reflector`

Reflect incoming mDNS requests to all allowed network interfaces.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.server.allow-interfaces`

List of network interfaces that should be used by the `avahi-daemon`. Other interfaces will be ignored. If `null`, all local interfaces except loopback and point-to-point will be used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.server.allow-point-to-point`

Whether to use POINTTOPOINT interfaces. Might make mDNS unreliable due to usually large latencies with such links and opens a potential security hole by allowing mDNS access from Internet connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.server.browse-domains`

List of non-local DNS domains to be browsed.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.server.cache-entries-max`

Number of resource records to be cached per interface. Use 0 to disable caching. Avahi daemon defaults to 4096 if not set.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.server.deny-interfaces`

List of network interfaces that should be ignored by the `avahi-daemon`. Other unspecified interfaces will be used, unless `allow-interfaces` is set. This option takes precedence over `allow-interfaces`.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.server.domain-name`

Domain name for all advertisements.

**Type:** `null or string`

**Default:**

```nix
"local"
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.server.host-name`

Host name advertised on the LAN. If unset, Avahi will use the system host name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.server.use-ipv4`

Whether to use IPv4.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.settings.server.use-ipv6`

Whether to use IPv6.

**Type:** `boolean`

**Default:**

```nix
config.networking.enableIPv6
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)

## `services.avahi.wideArea`

Whether to enable wide-area service discovery.

It is recommended to keep this options disabled as it exposes the system to `CVE-2024-52615`/`GHSA-x6vp-f33h-h32g`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/avahi-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/avahi-daemon.nix)
