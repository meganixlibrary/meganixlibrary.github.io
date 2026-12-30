---
title: "services.netbird"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.netbird"
license: "MIT"
options: 109
---

# services.netbird

## `services.netbird.enable`

Enables backward-compatible NetBird client service.

This is strictly equivalent to:

```nix
services.netbird.clients.default = {
  port = 51820;
  name = "netbird";
  interface = "wt0";
  hardened = false;
};
```

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.package`

The netbird package to use.

**Type:** `package`

**Default:**

```nix
pkgs.netbird
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients`

Attribute set of NetBird client daemons, by default each one will:

1.  be manageable using dedicated tooling:

- `netbird-<name>` script,
- `NetBird - netbird-<name>` graphical interface when appropriate (see `ui.enable`),

2.  run as a `netbird-<name>.service`,
3.  listen for incoming remote connections on the port `51820` (`openFirewall` by default),
4.  manage the `netbird-<name>` wireguard interface,
5.  use the `/var/lib/netbird-<name>/config.json` configuration file,
6.  override `/var/lib/netbird-<name>/config.json` with values from `/etc/netbird-<name>/config.d/*.json`,
7.  (`hardened`) be locally manageable by `netbird-<name>` system group,

With following caveats:

- multiple daemons will interfere with each other's DNS resolution of `netbird.cloud`, but should remain fully operational otherwise. Setting up custom (non-conflicting) DNS zone is currently possible only when self-hosting.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  services.netbird.clients.wt0.port = 51820;
  services.netbird.clients.personal.port = 51821;
  services.netbird.clients.work1.port = 51822;
}
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.autoStart`

Start the service with the system.

As of 2024-02-13 it is not possible to start a NetBird client daemon without immediately connecting to the network, but it is [planned for a near future](https://github.com/netbirdio/netbird/projects/2#card-91718018).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.bin.suffix`

A system group name for this client instance.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.config`

Additional configuration that exists before the first start and later overrides the existing values in `config.json`.

It is mostly helpful to manage configuration ignored/not yet implemented outside of `netbird up` invocation.

WARNING: this is not an upstream feature, it could break in the future (by having lower priority) after upstream implements an equivalent.

It is implemented as a `preStart` script which overrides `config.json` with content of `/etc/netbird-‹name›/config.d/*.json` files. This option manages specifically `50-nixos.json` file.

Consult [the source code](https://github.com/netbirdio/netbird/blob/88747e3e0191abc64f1e8c7ecc65e5e50a1527fd/client/internal/config.go#L49-L82) or inspect existing file for a complete list of available configurations.

**Type:** `JSON value`

**Default:**

```nix
{
  DisableAutoConnect = !client.autoStart;
  WgIface = client.interface;
  WgPort = client.port;
} // optionalAttrs (client.dns-resolver.address != null) {
  CustomDNSAddress = "${client.dns-resolver.address}:${toString client.dns-resolver.port}";
}
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.dir.baseName`

A systemd service name to use (without `.service` suffix).

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.dir.runtime`

A runtime directory used by NetBird client.

**Type:** `absolute path`

**Default:**

```nix
"/var/run/netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.dir.state`

A state directory used by NetBird client to store `config.json`, `state.json` & `resolv.conf`.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.dns-resolver.address`

An explicit address that NetBird will serve `*.netbird.cloud.` (usually) entries on.

NetBird serves DNS on it's own (dynamic) client address by default.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.123"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.dns-resolver.port`

A port to serve DNS entries on when `dns-resolver.address` is enabled.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
53
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.environment`

Environment for the netbird service, used to pass configuration options.

**Type:** `attribute set of string`

**Default:**

```nix
{
  NB_STATE_DIR = client.dir.state;
  NB_CONFIG = "${client.dir.state}/config.json";
  NB_DAEMON_ADDR = "unix://${client.dir.runtime}/sock";
  NB_INTERFACE_NAME = client.interface;
  NB_LOG_FILE = mkOptionDefault "console";
  NB_LOG_LEVEL = client.logLevel;
  NB_SERVICE = client.service.name;
  NB_WIREGUARD_PORT = toString client.port;
} // optionalAttrs (client.dns-resolver.address != null) {
  NB_DNS_RESOLVER_ADDRESS = "${client.dns-resolver.address}:${toString client.dns-resolver.port}";
}
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.hardened`

Hardened service:

- runs as a dedicated user with minimal set of permissions (see caveats),
- restricts daemon configuration socket access to dedicated user group (you can grant access to it with `users.users."<user>".extraGroups = [ netbird-‹name› ]`),

Even though the local system resources access is restricted:

- `CAP_NET_RAW`, `CAP_NET_ADMIN` and `CAP_BPF` still give unlimited network manipulation possibilites,
- older kernels don't have `CAP_BPF` and use `CAP_SYS_ADMIN` instead,

Known security features that are not (yet) integrated into the module:

- 2024-02-14: `rosenpass` is an experimental feature configurable solely through `--enable-rosenpass` flag on the `netbird up` command, see [the docs](https://docs.netbird.io/how-to/enable-post-quantum-cryptography)

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.interface`

Name of the network interface managed by this client.

**Type:** `string`

**Default:**

```nix
"nb-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.logLevel`

Log level of the NetBird daemon.

**Type:** `one of "panic", "fatal", "error", "warn", "warning", "info", "debug", "trace"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.login.enable`

Whether to enable automated login for NetBird client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.login.setupKeyFile`

A Setup Key file path used for automated login of the machine.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/netbird-priv/setup-key"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.login.systemdDependencies`

Additional systemd dependencies required to succeed before the Setup Key file becomes available.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "sops-install-secrets.service" ]
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.name`

Primary name for use (as a suffix) in:

- systemd service name,
- hardened user name and group,
- [systemd `*Directory=`](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#RuntimeDirectory=) names,
- desktop application identification,

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.openFirewall`

Opens up firewall `port` for communication between NetBird peers directly over LAN or public IP, without using (internet-hosted) TURN servers as intermediaries.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.openInternalFirewall`

Opens up internal firewall ports for the NetBird's network interface.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.port`

Port the NetBird client listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Example:**

```nix
51820
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.service.name`

A systemd service name to use (without `.service` suffix).

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.suffixedName`

A systemd service name to use (without `.service` suffix).

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.ui.enable`

Controls presence of `netbird-ui` wrapper for this NetBird client.

**Type:** `boolean`

**Default:**

```nix
client.ui.enable
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.user.group`

A system group name for this client instance.

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.clients.<name>.user.name`

A system user name for this client instance.

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.relay.enable`

Whether to enable Netbird's Relay Service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.package`

The netbird-relay package to use.

**Type:** `package`

**Default:**

```nix
pkgs.netbird-relay
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.authSecretFile`

Path (as string) to a file containing the auth-secret used by netbird to connect to the relay server. It will populate `NB_AUTH_SECRET`

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/auth_secret"
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.environmentFile`

Path (as string) to an environmentFile with the netbird relay environment variables. You can find all the variables under [Relay runtime env variables](https://docs.netbird.io/selfhosted/environment-variables#runtime-variables-2).

WARNING: You must manually open any port configured via environmentFile. If you use an Internet domain privileged port (e.g 443), add CAP_NET_BIND_SERVICE to systemd's CapabilityBoundingSet and AmbientCapabilities

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/netbird-relay.env"
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.openFirewall`

Open STUN ports in the firewall for the netbird relay.

WARNING: You must manually open listen-address port/tcp and port 80/tcp, if you are exposing the relay directly to the internet. Review [set-up-external-relays](https://docs.netbird.io/selfhosted/maintenance/scaling/set-up-external-relays)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.settings`

Settings to configure the netbird relay. Converted automatically into cli args, check all the options with `netbird-relay --help`

**Type:** `open submodule of (null or boolean or string or list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.settings.enable-stun`

Enable embedded STUN server

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.settings.exposed-address`

Exposed address for peers. Address told to the peers to connect to

**Type:** `string`

**Example:**

```nix
"rels://relay.example.com:443"
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.settings.health-listen-address`

Listen address of healthcheck server

**Type:** `string`

**Default:**

```nix
":9000"
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.settings.listen-address`

The host address and port separated by colon where the relay will listen

**Type:** `string`

**Default:**

```nix
":33080"
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.settings.log-level`

Log level of the netbird relay service

**Type:** `one of "panic", "fatal", "error", "warn", "info", "debug", "trace"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.settings.metrics-port`

Metrics endpoint http port. Metrics are accessible under host:metrics-port/metrics

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9092
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.relay.settings.stun-ports`

STUN server UDP ports

**Type:** `list of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
[
  3478
]
```

**Declared in:** [nixos/modules/services/networking/netbird/netbird-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/netbird-relay.nix)

## `services.netbird.server.enable`

Whether to enable Netbird Server stack, comprising the dashboard, management API and signal service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/server.nix)

## `services.netbird.server.enableNginx`

Whether to enable Nginx reverse-proxy for the netbird server services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/server.nix)

## `services.netbird.server.coturn.enable`

Whether to enable a Coturn server for Netbird, will also open the firewall on the configured range.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/coturn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/coturn.nix)

## `services.netbird.server.coturn.domain`

The domain under which the coturn server runs.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/netbird/coturn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/coturn.nix)

## `services.netbird.server.coturn.openPorts`

The list of ports used by coturn for listening to open in the firewall.

**Type:** `list of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
with config.services.coturn; [
  listening-port
  alt-listening-port
  tls-listening-port
  alt-tls-listening-port
];
```

**Declared in:** [nixos/modules/services/networking/netbird/coturn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/coturn.nix)

## `services.netbird.server.coturn.password`

The password of the user used by netbird to connect to the coturn server. Be advised this will be world readable in the nix store.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/netbird/coturn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/coturn.nix)

## `services.netbird.server.coturn.passwordFile`

The path to a file containing the password of the user used by netbird to connect to the coturn server.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/netbird/coturn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/coturn.nix)

## `services.netbird.server.coturn.useAcmeCertificates`

Whether to use ACME certificates corresponding to the given domain for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/netbird/coturn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/coturn.nix)

## `services.netbird.server.coturn.user`

The username used by netbird to connect to the coturn server.

**Type:** `string`

**Default:**

```nix
"netbird"
```

**Declared in:** [nixos/modules/services/networking/netbird/coturn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/coturn.nix)

## `services.netbird.server.dashboard.enable`

Whether to enable the static netbird dashboard frontend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/dashboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/dashboard.nix)

## `services.netbird.server.dashboard.enableNginx`

Whether to enable Nginx reverse-proxy to serve the dashboard.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/dashboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/dashboard.nix)

## `services.netbird.server.dashboard.package`

The netbird-dashboard package to use.

**Type:** `package`

**Default:**

```nix
pkgs.netbird-dashboard
```

**Declared in:** [nixos/modules/services/networking/netbird/dashboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/dashboard.nix)

## `services.netbird.server.dashboard.domain`

The domain under which the dashboard runs.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/networking/netbird/dashboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/dashboard.nix)

## `services.netbird.server.dashboard.finalDrv`

The derivation containing the final templated dashboard.

**Type:** `package` (read only)

**Declared in:** [nixos/modules/services/networking/netbird/dashboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/dashboard.nix)

## `services.netbird.server.dashboard.managementServer`

The address of the management server, used for the API endpoints.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/netbird/dashboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/dashboard.nix)

## `services.netbird.server.dashboard.settings`

An attribute set that will be used to substitute variables when building the dashboard. Any values set here will be templated into the frontend and be public for anyone that can reach your website. The exact values sadly aren't documented anywhere. A starting point when searching for valid values is this [script](https://github.com/netbirdio/dashboard/blob/main/docker/init_react_envs.sh) The only mandatory value is 'AUTH_AUTHORITY' as we cannot set a default value here.

**Type:** `open submodule of attribute set of (string or boolean)`

**Default:**

```nix
''
  {
    AUTH_AUDIENCE = "netbird";
    AUTH_CLIENT_ID = "netbird";
    AUTH_SUPPORTED_SCOPES = "openid profile email";
    NETBIRD_AGENT_NETWORK_ENABLED = false;
    NETBIRD_AGENT_NETWORK_ONLY = false;
    NETBIRD_CLOUD = false;
    NETBIRD_LICENSED = false;
    NETBIRD_TOKEN_SOURCE = "idToken";
    USE_AUTH0 = false;
  }
''
```

**Declared in:** [nixos/modules/services/networking/netbird/dashboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/dashboard.nix)

## `services.netbird.server.domain`

The domain under which the netbird server runs.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/netbird/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/server.nix)

## `services.netbird.server.management.enable`

Whether to enable Netbird Management Service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.enableNginx`

Whether to enable Nginx reverse-proxy for the netbird management service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.package`

The netbird-management package to use.

**Type:** `package`

**Default:**

```nix
pkgs.netbird-management
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.disableAnonymousMetrics`

Disables push of anonymous usage metrics to NetBird.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.disableSingleAccountMode`

If set to true, disables single account mode. The `singleAccountModeDomain` property will be ignored and every new user will have a separate NetBird account.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.dnsDomain`

Domain used for peer resolution.

**Type:** `string`

**Default:**

```nix
"netbird.selfhosted"
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.domain`

The domain under which the management API runs.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.extraOptions`

Additional options given to netbird-mgmt as commandline arguments.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.logLevel`

Log level of the netbird services.

**Type:** `one of "ERROR", "WARN", "INFO", "DEBUG"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.metricsPort`

Internal port of the metrics server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9090
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.oidcConfigEndpoint`

The oidc discovery endpoint.

**Type:** `string`

**Example:**

```nix
"https://example.eu.auth0.com/.well-known/openid-configuration"
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.port`

Internal port of the management server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8011
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.settings`

Configuration of the netbird management server. Options containing secret data should be set to an attribute set containing the attribute \_secret

- a string pointing to a file containing the value the option should be set to. See the example to get a better picture of this: in the resulting management.json file, the `DataStoreEncryptionKey` key will be set to the contents of the /run/agenix/netbird_mgmt-data_store_encryption_key file.

**Type:** `JSON value`

**Default:**

```nix
defaultSettings = {
  Stuns = [
    {
      Proto = "udp";
      URI = "stun:${cfg.turnDomain}:3478";
      Username = "";
      Password = null;
    }
  ];

  TURNConfig = {
    Turns = [
      {
        Proto = "udp";
        URI = "turn:${cfg.turnDomain}:3478";
        Username = "netbird";
        Password = "netbird";
      }
    ];

    CredentialsTTL = "12h";
    Secret = "not-secure-secret";
    TimeBasedCredentials = false;
  };

  Signal = {
    Proto = "https";
    URI = "${cfg.domain}:443";
    Username = "";
    Password = null;
  };

  ReverseProxy = {
    TrustedHTTPProxies = [ ];
    TrustedHTTPProxiesCount = 0;
    TrustedPeers = [ "0.0.0.0/0" ];
  };

  Datadir = "${stateDir}/data";
  DataStoreEncryptionKey = "genEVP6j/Yp2EeVujm0zgqXrRos29dQkpvX0hHdEUlQ=";
  StoreConfig = { Engine = "sqlite"; };

  HttpConfig = {
    Address = "127.0.0.1:${toString cfg.port}";
    IdpSignKeyRefreshEnabled = true;
    OIDCConfigEndpoint = cfg.oidcConfigEndpoint;
  };

  IdpManagerConfig = {
    ManagerType = "none";
    ClientConfig = {
      Issuer = "";
      TokenEndpoint = "";
      ClientID = "netbird";
      ClientSecret = "";
      GrantType = "client_credentials";
    };

    ExtraConfig = { };
    Auth0ClientCredentials = null;
    AzureClientCredentials = null;
    KeycloakClientCredentials = null;
    ZitadelClientCredentials = null;
  };

  DeviceAuthorizationFlow = {
    Provider = "none";
    ProviderConfig = {
      Audience = "netbird";
      Domain = null;
      ClientID = "netbird";
      TokenEndpoint = null;
      DeviceAuthEndpoint = "";
      Scope = "openid profile email offline_access api";
      UseIDToken = false;
    };
  };

  PKCEAuthorizationFlow = {
    ProviderConfig = {
      Audience = "netbird";
      ClientID = "netbird";
      ClientSecret = "";
      AuthorizationEndpoint = "";
      TokenEndpoint = "";
      Scope = "openid profile email offline_access api";
      RedirectURLs = "http://localhost:53000";
      UseIDToken = false;
    };
  };
};
```

**Example:**

```nix
{
  DataStoreEncryptionKey = {
    _secret = "/run/agenix/netbird_mgmt-data_store_encryption_key";
  };
}
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.singleAccountModeDomain`

Enables single account mode. This means that all the users will be under the same account grouped by the specified domain. If the installation has more than one account, the property is ineffective.

**Type:** `string`

**Default:**

```nix
"netbird.selfhosted"
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.turnDomain`

The domain of the TURN server to use.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.management.turnPort`

The port of the TURN server to use.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3478
```

**Declared in:** [nixos/modules/services/networking/netbird/management.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/management.nix)

## `services.netbird.server.signal.enable`

Whether to enable Netbird's Signal Service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/signal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/signal.nix)

## `services.netbird.server.signal.enableNginx`

Whether to enable Nginx reverse-proxy for the netbird signal service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird/signal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/signal.nix)

## `services.netbird.server.signal.package`

The netbird-signal package to use.

**Type:** `package`

**Default:**

```nix
pkgs.netbird-signal
```

**Declared in:** [nixos/modules/services/networking/netbird/signal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/signal.nix)

## `services.netbird.server.signal.domain`

The domain name for the signal service.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/netbird/signal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/signal.nix)

## `services.netbird.server.signal.extraOptions`

Additional options given to netbird-signal as commandline arguments.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/netbird/signal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/signal.nix)

## `services.netbird.server.signal.logLevel`

Log level of the netbird signal service.

**Type:** `one of "ERROR", "WARN", "INFO", "DEBUG"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/networking/netbird/signal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/signal.nix)

## `services.netbird.server.signal.metricsPort`

Internal port of the metrics server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9091
```

**Declared in:** [nixos/modules/services/networking/netbird/signal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/signal.nix)

## `services.netbird.server.signal.port`

Internal port of the signal server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8012
```

**Declared in:** [nixos/modules/services/networking/netbird/signal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird/signal.nix)

## `services.netbird.tunnels`

Alias of [`services.netbird.clients`](#servicesnetbirdclients).

**Type:** `attribute set of (submodule)`

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.autoStart`

Start the service with the system.

As of 2024-02-13 it is not possible to start a NetBird client daemon without immediately connecting to the network, but it is [planned for a near future](https://github.com/netbirdio/netbird/projects/2#card-91718018).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.bin.suffix`

A system group name for this client instance.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.config`

Additional configuration that exists before the first start and later overrides the existing values in `config.json`.

It is mostly helpful to manage configuration ignored/not yet implemented outside of `netbird up` invocation.

WARNING: this is not an upstream feature, it could break in the future (by having lower priority) after upstream implements an equivalent.

It is implemented as a `preStart` script which overrides `config.json` with content of `/etc/netbird-‹name›/config.d/*.json` files. This option manages specifically `50-nixos.json` file.

Consult [the source code](https://github.com/netbirdio/netbird/blob/88747e3e0191abc64f1e8c7ecc65e5e50a1527fd/client/internal/config.go#L49-L82) or inspect existing file for a complete list of available configurations.

**Type:** `JSON value`

**Default:**

```nix
{
  DisableAutoConnect = !client.autoStart;
  WgIface = client.interface;
  WgPort = client.port;
} // optionalAttrs (client.dns-resolver.address != null) {
  CustomDNSAddress = "${client.dns-resolver.address}:${toString client.dns-resolver.port}";
}
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.dir.baseName`

A systemd service name to use (without `.service` suffix).

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.dir.runtime`

A runtime directory used by NetBird client.

**Type:** `absolute path`

**Default:**

```nix
"/var/run/netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.dir.state`

A state directory used by NetBird client to store `config.json`, `state.json` & `resolv.conf`.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.dns-resolver.address`

An explicit address that NetBird will serve `*.netbird.cloud.` (usually) entries on.

NetBird serves DNS on it's own (dynamic) client address by default.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.123"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.dns-resolver.port`

A port to serve DNS entries on when `dns-resolver.address` is enabled.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
53
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.environment`

Environment for the netbird service, used to pass configuration options.

**Type:** `attribute set of string`

**Default:**

```nix
{
  NB_STATE_DIR = client.dir.state;
  NB_CONFIG = "${client.dir.state}/config.json";
  NB_DAEMON_ADDR = "unix://${client.dir.runtime}/sock";
  NB_INTERFACE_NAME = client.interface;
  NB_LOG_FILE = mkOptionDefault "console";
  NB_LOG_LEVEL = client.logLevel;
  NB_SERVICE = client.service.name;
  NB_WIREGUARD_PORT = toString client.port;
} // optionalAttrs (client.dns-resolver.address != null) {
  NB_DNS_RESOLVER_ADDRESS = "${client.dns-resolver.address}:${toString client.dns-resolver.port}";
}
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.hardened`

Hardened service:

- runs as a dedicated user with minimal set of permissions (see caveats),
- restricts daemon configuration socket access to dedicated user group (you can grant access to it with `users.users."<user>".extraGroups = [ netbird-‹name› ]`),

Even though the local system resources access is restricted:

- `CAP_NET_RAW`, `CAP_NET_ADMIN` and `CAP_BPF` still give unlimited network manipulation possibilites,
- older kernels don't have `CAP_BPF` and use `CAP_SYS_ADMIN` instead,

Known security features that are not (yet) integrated into the module:

- 2024-02-14: `rosenpass` is an experimental feature configurable solely through `--enable-rosenpass` flag on the `netbird up` command, see [the docs](https://docs.netbird.io/how-to/enable-post-quantum-cryptography)

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.interface`

Name of the network interface managed by this client.

**Type:** `string`

**Default:**

```nix
"nb-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.logLevel`

Log level of the NetBird daemon.

**Type:** `one of "panic", "fatal", "error", "warn", "warning", "info", "debug", "trace"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.login.enable`

Whether to enable automated login for NetBird client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.login.setupKeyFile`

A Setup Key file path used for automated login of the machine.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/netbird-priv/setup-key"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.login.systemdDependencies`

Additional systemd dependencies required to succeed before the Setup Key file becomes available.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "sops-install-secrets.service" ]
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.name`

Primary name for use (as a suffix) in:

- systemd service name,
- hardened user name and group,
- [systemd `*Directory=`](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#RuntimeDirectory=) names,
- desktop application identification,

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.openFirewall`

Opens up firewall `port` for communication between NetBird peers directly over LAN or public IP, without using (internet-hosted) TURN servers as intermediaries.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.openInternalFirewall`

Opens up internal firewall ports for the NetBird's network interface.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.port`

Port the NetBird client listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Example:**

```nix
51820
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.service.name`

A systemd service name to use (without `.service` suffix).

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.suffixedName`

A systemd service name to use (without `.service` suffix).

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.ui.enable`

Controls presence of `netbird-ui` wrapper for this NetBird client.

**Type:** `boolean`

**Default:**

```nix
client.ui.enable
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.user.group`

A system group name for this client instance.

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.tunnels.<name>.user.name`

A system user name for this client instance.

**Type:** `string`

**Default:**

```nix
"netbird-‹name›"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.ui.enable`

Controls presence `netbird-ui` wrappers, defaults to presence of graphical sessions.

**Type:** `boolean`

**Default:**

```nix
config.services.displayManager.sessionPackages != [ ] || config.services.xserver.enable
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.ui.package`

The netbird-ui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.netbird-ui
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)

## `services.netbird.useRoutingFeatures`

Enables settings required for NetBird's routing features: Network Resources, Network Routes & Exit Nodes.

When set to `client` or `both`, reverse path filtering will be set to loose instead of strict. When set to `server` or `both`, IP forwarding will be enabled.

**Type:** `one of "none", "client", "server", "both"`

**Default:**

```nix
"none"
```

**Example:**

```nix
"server"
```

**Declared in:** [nixos/modules/services/networking/netbird.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netbird.nix)
