---
title: "services.tor"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tor"
license: "MIT"
options: 42
---

# services.tor

**Parts of this page:**

- [services.tor.settings](tor/settings.md): 144 options on 2 pages

## `services.tor.enable`

Whether to enable Tor daemon. By default, the daemon is run without relay, exit, bridge or client connectivity.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.enableGeoIP`

Whether to enable use of GeoIP databases. Disabling this will disable by-country statistics for bridges and relays and some client and third-party software functionality.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.package`

The tor package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tor
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.client.enable`

Whether to enable the routing of application connections. You might want to disable this if you plan running a dedicated Tor relay.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.client.dns.enable`

Whether to enable DNS resolver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.client.onionServices`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceDir).

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx = {
    clientAuthorizations = [
      "/run/keys/tor/alice.prv.x25519"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.client.onionServices.<name>.clientAuthorizations`

Clients' authorizations for a v3 onion service, as a list of files containing each one private key, in the format:

```
descriptor:x25519:<base32-private-key>
```

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#_client_authorization).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/keys/tor/alice.prv.x25519"
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.client.socksListenAddress`

Bind to this address to listen for connections from Socks-speaking applications.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or (submodule)`

**Default:**

```nix
{
  IsolateDestAddr = true;
  addr = "127.0.0.1";
  port = 9050;
}
```

**Example:**

```nix
{
  IsolateDestAddr = true;
  addr = "192.168.0.1";
  port = 9090;
}
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.client.transparentProxy.enable`

Whether to enable transparent proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.controlSocket.enable`

Whether to enable control socket, created in `/run/tor/control`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.obfs4Package`

The obfs4 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.obfs4
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.openFirewall`

Whether to enable opening of the relay port(s) in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.enable`

Whether to enable relaying of Tor traffic for others.

See <https://www.torproject.org/docs/tor-doc-relay> for details.

Setting this to true requires setting [`services.tor.relay.role`](#servicestorrelayrole) and [`services.tor.settings.ORPort`](tor/settings.md#servicestorsettingsorport) options.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceDir).

> **Warning:** Because `tor.service` runs in its own `RootDirectory=`, when using a onion service to reverse-proxy to a Unix socket, you need to make that Unix socket available within the mount namespace of `tor.service`.
>
> When you can configure your service to create its socket in `/tmp`, this can be done with:
>
> ```nix
> systemd.services.${your-service} = {
>   unitConfig.JoinsNamespaceOf = [ "tor.service" ];`
>   serviceConfig.PrivateTmp = true;
> };
> ```
>
> Otherwise, you can use:
>
> ```nix
> systemd.services.tor.serviceConfig.BindPaths = [ "/path/to/your-service/socket/directory" ];
> ```
>
> but you have to be sure that `/path/to/socket/directory` exists before `tor.service` is started and is not deleted and recreated between restarts of `your-service`, or you'll need to restart `tor.service` to refresh the `BindPaths=`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "example.org/www" = {
    authorizedClients = [
      "descriptor:x25519:XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
    ];
    map = [
      80
    ];
  };
}
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.authorizeClient`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceAuthorizeClient).

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.authorizeClient.authType`

Either `"basic"` for a general-purpose authorization protocol or `"stealth"` for a less scalable protocol that also hides service activity from unauthorized clients.

**Type:** `one of "basic", "stealth"`

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.authorizeClient.clientNames`

Only clients that are listed here are authorized to access the hidden service. Generated authorization data can be found in `/var/lib/tor/onion/$name/hostname`. Clients need to put this authorization data in their configuration file using [`services.tor.settings.HidServAuth`](tor/settings/HidServAuth.md#servicestorsettingshidservauth-1).

**Type:** `non-empty (list of string matching the pattern [A-Za-z0-9+-_]+)`

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.authorizedClients`

Authorized clients for a v3 onion service, as a list of public key, in the format:

```
descriptor:x25519:<base32-public-key>
```

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#_client_authorization).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "descriptor:x25519:XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.map`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServicePort).

**Type:** `list of (16 bit unsigned integer; between 0 and 65535 (both inclusive) or (submodule))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    port = 9000;
    target = {
      addr = "127.0.0.1";
      port = 9123;
    };
  }
]
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.path`

Path where to store the data files of the hidden service. If the `secretKey` is null this defaults to `/var/lib/tor/onion/$onion`, otherwise to `/run/tor/onion/$onion`.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.secretKey`

Secret key of the onion service. If null, Tor reuses any preexisting secret key (in `path`) or generates a new one. The associated public key and hostname are deterministically regenerated from this file if they do not exist.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/tor/onion/expyuzz4wqqyqhjn/hs_ed25519_secret_key"
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.settings`

Settings of the onion service. See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#_hidden_service_options).

**Type:** `open submodule of settings option`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.settings.HiddenServiceAllowUnknownPorts`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceAllowUnknownPorts).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.settings.HiddenServiceDirGroupReadable`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceDirGroupReadable).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.settings.HiddenServiceExportCircuitID`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceExportCircuitID).

**Type:** `null or value "haproxy" (singular enum)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.settings.HiddenServiceMaxStreams`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceMaxStreams).

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.settings.HiddenServiceMaxStreamsCloseCircuit`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceMaxStreamsCloseCircuit).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.settings.HiddenServiceNumIntroductionPoints`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceNumIntroductionPoints).

**Type:** `null or integer between 0 and 20 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.settings.HiddenServiceSingleHopMode`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceSingleHopMode).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.settings.RendPostPeriod`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#RendPostPeriod).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.onionServices.<name>.version`

See [torrc manual](https://2019.www.torproject.org/docs/tor-manual.html.en#HiddenServiceVersion).

**Type:** `null or one of 2, 3`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.relay.role`

Your role in Tor network. There're several options:

- `exit`: An exit relay. This allows Tor users to access regular Internet services through your public IP.

  You can specify which services Tor users may access via your exit relay using `settings.ExitPolicy` option.

- `relay`: Regular relay. This allows Tor users to relay onion traffic to other Tor nodes, but not to public Internet.

  See <https://www.torproject.org/docs/tor-doc-relay.html.en> for more info.

- `bridge`: Regular bridge. Works like a regular relay, but doesn't list you in the public relay directory and hides your Tor node behind obfs4proxy.

  Using this option will make Tor advertise your bridge to users through various mechanisms like <https://bridges.torproject.org/>, though.

  See <https://www.torproject.org/docs/bridges.html.en> for more info.

- `private-bridge`: Private bridge. Works like regular bridge, but does not advertise your node in any way.

  Using this role means that you won't contribute to Tor network in any way unless you advertise your node yourself in some way.

  Use this if you want to run a private bridge, for example because you'll give out your bridge addr manually to your friends.

  Switching to this role after measurable time in "bridge" role is pretty useless as some Tor users would have learned about your node already. In the latter case you can still change `port` option.

  See <https://www.torproject.org/docs/bridges.html.en> for more info.

> **Important:** Running an exit relay may expose you to abuse complaints. See <https://www.torproject.org/faq.html.en#ExitPolicies> for more info.

> **Important:** Note that some misconfigured and/or disrespectful towards privacy sites will block you even if your relay is not an exit relay. That is, just being listed in a public relay directory can have unwanted consequences.
>
> Which means you might not want to use this role if you browse public Internet from the same network as your relay, unless you want to write e-mails to those sites (you should!).

> **Important:** WARNING: THE FOLLOWING PARAGRAPH IS NOT LEGAL ADVICE. Consult with your lawyer when in doubt.
>
> The `bridge` role should be safe to use in most situations (unless the act of forwarding traffic for others is a punishable offence under your local laws, which would be pretty insane as it would make ISP illegal).

**Type:** `one of "exit", "relay", "bridge", "private-bridge"`

**Declared in:** [nixos/modules/services/security/tor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tor.nix)

## `services.tor.torsocks.enable`

Whether to build `/etc/tor/torsocks.conf` containing the specified global torsocks configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/torsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torsocks.nix)

## `services.tor.torsocks.allowInbound`

Set Torsocks to accept inbound connections. If set to `true`, listen() and accept() will be allowed to be used with non localhost address.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/torsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torsocks.nix)

## `services.tor.torsocks.fasterServer`

IP/Port of the Tor SOCKS server for torsocks-faster wrapper suitable for HTTP. Currently, hostnames are NOT supported by torsocks.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:9063"
```

**Example:**

```nix
"192.168.0.20:1234"
```

**Declared in:** [nixos/modules/services/security/torsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torsocks.nix)

## `services.tor.torsocks.onionAddrRange`

Tor hidden sites do not have real IP addresses. This specifies what range of IP addresses will be handed to the application as "cookies" for .onion names. Of course, you should pick a block of addresses which you aren't going to ever need to actually connect to. This is similar to the MapAddress feature of the main tor daemon.

**Type:** `string`

**Default:**

```nix
"127.42.42.0/24"
```

**Declared in:** [nixos/modules/services/security/torsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torsocks.nix)

## `services.tor.torsocks.server`

IP/Port of the Tor SOCKS server. Currently, hostnames are NOT supported by torsocks.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:9050"
```

**Example:**

```nix
"192.168.0.20:1234"
```

**Declared in:** [nixos/modules/services/security/torsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torsocks.nix)

## `services.tor.torsocks.socks5Password`

SOCKS5 password. The `TORSOCKS_PASSWORD` environment variable overrides this option if it is set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"sekret"
```

**Declared in:** [nixos/modules/services/security/torsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torsocks.nix)

## `services.tor.torsocks.socks5Username`

SOCKS5 username. The `TORSOCKS_USERNAME` environment variable overrides this option if it is set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"bob"
```

**Declared in:** [nixos/modules/services/security/torsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torsocks.nix)

## `services.tor.tsocks.enable`

Whether to build tsocks wrapper script to relay application traffic via Tor.

> **Important:** You shouldn't use this unless you know what you're doing because your installation of Tor already comes with its own superior (doesn't leak DNS queries) `torsocks` wrapper which does pretty much exactly the same thing as this.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/torify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torify.nix)

## `services.tor.tsocks.config`

Extra configuration. Contents will be added verbatim to TSocks configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/security/torify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torify.nix)

## `services.tor.tsocks.server`

IP address of TOR client to use.

**Type:** `string`

**Default:**

```nix
"localhost:9050"
```

**Example:**

```nix
"192.168.0.20"
```

**Declared in:** [nixos/modules/services/security/torify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/torify.nix)
