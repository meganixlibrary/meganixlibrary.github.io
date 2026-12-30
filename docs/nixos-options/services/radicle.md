---
title: "services.radicle"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.radicle"
license: "MIT"
options: 93
---

# services.radicle

## `services.radicle.enable`

Whether to enable Radicle Seed Node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.package`

The radicle-node package to use.

**Type:** `package`

**Default:**

```nix
pkgs.radicle-node
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.checkConfig`

Whether to enable checking the `config.json` file resulting from [`services.radicle.settings`](#servicesradiclesettings).

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.ci.adapters.native.instances`

radicle-native-ci adapter instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/adapters/native.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/adapters/native.nix)

## `services.radicle.ci.adapters.native.instances.<name>.enable`

Whether to enable this radicle-native-ci instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/adapters/native.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/adapters/native.nix)

## `services.radicle.ci.adapters.native.instances.<name>.package`

The radicle-native-ci package to use.

**Type:** `package`

**Default:**

```nix
pkgs.radicle-native-ci
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/adapters/native.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/adapters/native.nix)

## `services.radicle.ci.adapters.native.instances.<name>.name`

Adapter name that is used in the radicle-ci-broker configuration. Defaults to the attribute name.

**Type:** `string`

**Declared in:** [nixos/modules/services/continuous-integration/radicle/adapters/native.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/adapters/native.nix)

## `services.radicle.ci.adapters.native.instances.<name>.runtimePackages`

Packages added to the adapter's `PATH`.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [
  bash
  coreutils
  curl
  gawk
  gitMinimal
  gnused
  wget
]
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/adapters/native.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/adapters/native.nix)

## `services.radicle.ci.adapters.native.instances.<name>.settings`

Configuration of radicle-native-ci. See <https://radicle.network/nodes/seed.radicle.dev/rad:z3qg5TKmN83afz2fj9z3fQjU8vaYE#configuration> for more information.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/adapters/native.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/adapters/native.nix)

## `services.radicle.ci.adapters.native.instances.<name>.settings.base_url`

Base URL for build logs (mandatory for access from CI broker page).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/adapters/native.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/adapters/native.nix)

## `services.radicle.ci.adapters.native.instances.<name>.settings.log`

File where radicle-native-ci should write the run log.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.radicle.ci.broker.logDir}/adapters/native/‹name›.log"
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/adapters/native.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/adapters/native.nix)

## `services.radicle.ci.adapters.native.instances.<name>.settings.state`

Directory where per-run directories are stored.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.radicle.ci.broker.stateDir}/adapters/native/‹name›"
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/adapters/native.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/adapters/native.nix)

## `services.radicle.ci.broker.enable`

Whether to enable radicle-ci-broker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.enableHardening`

Whether to enable systemd hardening.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.package`

The radicle-ci-broker package to use.

**Type:** `package`

**Default:**

```nix
pkgs.radicle-ci-broker
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.checkConfig`

Whether to enable checking the `ci-broker.yaml` file resulting from [`services.radicle.ci.broker.settings`](#servicesradiclecibrokersettings).

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.logDir`

Log directory of radicle-ci-broker.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/radicle-ci"
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.logLevel`

Log level for radicle-ci-broker, set via the `RUST_LOG` environment variable. See [RUST_LOG](https://docs.rs/env_logger/latest/env_logger/#enabling-logging) for the format.

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.settings`

Configuration of radicle-ci-broker. See <https://radicle.network/nodes/seed.radicle.dev/rad:zwTxygwuz5LDGBq255RA2CbNGrz8/tree/doc/userguide.md#configuration> for more information.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  adapters.native = {
    command = lib.getExe pkgs.radicle-native-ci;
    config = { };
    config_env = "RADICLE_NATIVE_CI";
    env.PATH = lib.makeBinPath (with pkgs; [ bash coreutils ]);
  };

  triggers = [
    {
      adapter = "native";
      filters = [
        {
          And = [
            { HasFile = ".radicle/native.yaml"; }
            { Node = "z6MkgEMYod7Hxfy9qCvDv5hYHkZ4ciWmLFgfvm3Wn1b2w2FV"; }
            {
              Or = [
                "DefaultBranch"
                "PatchCreated"
                "PatchUpdated"
              ];
            }
          ];
        }
      ];
    }
  ];
}
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.settings.adapters`

CI adapters. See also the options under [services.radicle.ci.adapters](#servicesradicleciadaptersnativeinstances).

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.settings.adapters.<name>.command`

Adapter command to run.

**Type:** `string`

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.settings.adapters.<name>.env`

Environment variables to add when running the adapter.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.settings.db`

Database file path.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.radicle.ci.broker.stateDir}/ci-broker.db"
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.settings.report_dir`

Directory where HTML and JSON report pages are written.

**Type:** `null or absolute path`

**Default:**

```nix
"${config.services.radicle.ci.broker.stateDir}/reports"
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.settings.triggers`

CI triggers.

**Type:** `list of (open submodule of (JSON value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.settings.triggers.*.adapter`

Adapter name.

**Type:** `string`

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.settings.triggers.*.filters`

Trigger filter.

**Type:** `list of (JSON value)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.ci.broker.stateDir`

State directory of radicle-ci-broker.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/radicle-ci"
```

**Declared in:** [nixos/modules/services/continuous-integration/radicle/ci-broker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/radicle/ci-broker.nix)

## `services.radicle.httpd.enable`

Whether to enable Radicle HTTP gateway to radicle-node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.package`

The radicle-httpd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.radicle-httpd
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.aliases`

Alias and RID pairs to shorten git clone commands for repositories.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  heartwood = "rad:z3gqcJUoA1n9HaHKufZs5FCSGazv5";
}
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.extraArgs`

Extra arguments for `radicle-httpd`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.listenAddress`

The IP address on which `radicle-httpd` listens.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.listenPort`

The port on which `radicle-httpd` listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx`

With this option, you can customize an nginx virtual host which already has sensible defaults for `radicle-httpd`. Set to `{}` if you do not need any customization to the virtual host. If enabled, then by default, the `serverName` is `radicle-${config.networking.hostName}.${config.networking.domain}`, TLS is active, and certificates are acquired via ACME. If this is set to null (the default), no nginx virtual host will be configured.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  serverAliases = [
    "seed.${config.networking.domain}"
  ];
  enableACME = false;
  useACMEHost = config.networking.domain;
}
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.acmeFallbackHost`

Host which to proxy requests to if ACME challenge is not found. Useful if you want multiple hosts to be able to verify the same domain name.

With this option, you could request certificates for the present domain with an ACME client that is running on another host, which you would specify here.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.acmeRoot`

Directory for the ACME challenge, which is **public**. Don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.basicAuth`

Basic Auth protection for a vhost.

WARNING: This is implemented to store the password in plain text in the Nix store.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  user = "password";
};
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.default`

Makes this vhost the default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.extraConfig`

These lines go to the end of the vhost verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.forceSSL`

Whether to add a separate nginx server block that redirects (defaults to 301, configurable with `redirectCode`) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.globalRedirect`

If set, all requests for this host are redirected (defaults to 301, configurable with `redirectCode`) to the given hostname.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"newserver.example.org"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.http2`

Whether to enable the HTTP/2 protocol. Note that (as of writing) due to nginx's implementation, to disable HTTP/2 you have to disable it on all vhosts that use a given IP address / port. If there is one server block configured to enable http2, then it is enabled for all server blocks on this IP. See <https://stackoverflow.com/a/39466948/263061>.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.http3`

Whether to enable the HTTP/3 protocol. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that HTTP/3 support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/> HTTP/3 availability must be manually advertised, preferably in each location block.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.http3_hq`

Whether to enable the HTTP/0.9 protocol negotiation used in QUIC interoperability tests. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that special application protocol support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.kTLS`

Whether to enable kTLS support. Implementing TLS in the kernel (kTLS) improves performance by significantly reducing the need for copying operations between user space and the kernel. Required Nginx version 1.21.4 or later.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.listen`

Listen addresses and ports for this virtual host. IPv6 addresses must be enclosed in square brackets. Note: this option overrides `addSSL` and `onlySSL`.

If you only want to set the addresses manually and not the ports, take a look at `listenAddresses`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    addr = "195.154.1.1";
    port = 443;
    ssl = true;
  }
  {
    addr = "192.154.1.1";
    port = 80;
  }
  {
    addr = "unix:/var/run/nginx.sock";
  }
]
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.listen.*.addr`

Listen address.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.listen.*.extraParameters`

Extra parameters of this listen directive.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "backlog=1024"
  "deferred"
]
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.listen.*.port`

Port number to listen on. If unset and the listen address is not a socket then nginx defaults to 80.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.listen.*.proxyProtocol`

Enable PROXY protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.listen.*.ssl`

Enable SSL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.listenAddresses`

Listen addresses for this virtual host. Compared to `listen` this only sets the addresses and the ports are chosen automatically.

Note: This option overrides `networking.enableIPv6`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "127.0.0.1"
  "[::1]"
]
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations`

Declarative location config

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/" = {
    proxyPass = "http://localhost:3000";
  };
};
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.alias`

Alias directory for requests.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/your/alias/directory"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.basicAuth`

Basic Auth protection for a vhost.

WARNING: This is implemented to store the password in plain text in the Nix store.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  user = "password";
};
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.fastcgiParams`

FastCGI parameters to override. Unlike in the Nginx configuration file, overriding only some default parameters won't unset the default values for other parameters.

**Type:** `attribute set of (string or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.index`

Adds index directive.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"index.php index.html"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.proxyPass`

Adds proxy_pass directive and sets recommended proxy headers if recommendedProxySettings is enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://www.example.org/"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.proxyWebsockets`

Whether to support proxying websocket connections with HTTP/1.1.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.recommendedProxySettings`

Enable recommended proxy settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedProxySettings
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.recommendedUwsgiSettings`

Enable recommended uwsgi settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedUwsgiSettings
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.return`

Adds a return directive, for e.g. redirections.

**Type:** `null or string or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
"301 http://example.com$request_uri"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.root`

Root directory for requests.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/your/root/directory"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.tryFiles`

Adds try_files directive.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"$uri =404"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.useGrpcErrorPages`

Whether to configure error codes to be emitted as gRPC-compatible errors.

Should be set when proxying gRPC, and returning responses from nginx (like when adding authentication).

This defines a few `@grpc-*` locations inside the containing vhost.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.locations.<name>.uwsgiPass`

Adds uwsgi_pass directive and sets recommended proxy headers if recommendedUwsgiSettings is enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"unix:/run/example/example.sock"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.quic`

Whether to enable the QUIC transport protocol. Note that QUIC support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.redirectCode`

HTTP status used by `globalRedirect` and `forceSSL`. Possible usecases include temporary (302, 307) redirects, keeping the request method and body (307, 308), or explicitly resetting the method to GET (303). See <https://developer.mozilla.org/en-US/docs/Web/HTTP/Redirections>.

**Type:** `integer between 300 and 399 (both inclusive)`

**Default:**

```nix
301
```

**Example:**

```nix
308
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.rejectSSL`

Whether to listen for and reject all HTTPS connections to this vhost. Useful in [default](nginx/virtualHosts.md#servicesnginxvirtualhostsnamedefault) server blocks to avoid serving the certificate for another vhost. Uses the `ssl_reject_handshake` directive available in nginx versions 1.19.4 and above.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.reuseport`

Create an individual listening socket . It is required to specify only once on one of the hosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.root`

The path of the web root directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/data/webserver/docs"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.serverAliases`

Additional names of virtual hosts served by this virtual host configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "www.example.org"
  "example.org"
]
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.serverName`

Name of this virtual host. Defaults to attribute name in virtualHosts.

**Type:** `null or string`

**Default:**

```nix
"radicle-\${config.networking.hostName}.\${config.networking.domain}"
```

**Example:**

```nix
"example.org"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.sslCertificate`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.sslCertificateKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.sslTrustedCertificate`

Path to root SSL certificate for stapling and client certificates.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.cacert}/etc/ssl/certs/ca-bundle.crt"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.httpd.nginx.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.node.extraArgs`

Extra arguments for `radicle-node`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.node.listenAddress`

The IP address on which `radicle-node` listens.

**Type:** `string`

**Default:**

```nix
"[::]"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.node.listenPort`

The port on which `radicle-node` listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8776
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.node.openFirewall`

Whether to enable opening the firewall for `radicle-node`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.privateKey`

An SSH private key (as an absolute file path or Systemd credential name), usually generated by `rad auth`.

If set to the default value of `null`, radicle will import the private key from a credential named `dev.radicle.node.secret`.

If configured as a credential name it will be imported via `ImportCredential=` in the service configuration. Refer to the systemd-creds documentation for more details <https://systemd.io/CREDENTIALS/>

**Type:** `null or absolute path or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.privateKeyPassphrase`

A passphrase for an SSH private key (as a Systemd credential name), usually provided on generation of the key with `rad auth`.

If set to the default value of `null`, radicle will optionally import the passphrase from a credential named `dev.radicle.node.passphrase`.

If the passphrase is not set, radicle will prompt for it.

If configured as a credential name it will be imported via `ImportCredential=` in the service configuration. Refer to the systemd-creds documentation for more details <https://systemd.io/CREDENTIALS/>

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.publicKey`

An SSH public key (as an absolute file path or directly as a string), usually generated by `rad auth`.

Make sure to not include a comment if your key comes with a comment.

**Type:** `absolute path or string`

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)

## `services.radicle.settings`

See <https://radicle.network/nodes/iris.radicle.network/rad:z3gqcJUoA1n9HaHKufZs5FCSGazv5/tree/radicle/src/node/config.rs#L275>

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  web.pinned.repositories = [
    "rad:z3gqcJUoA1n9HaHKufZs5FCSGazv5" # heartwood
    "rad:z3trNYnLWS11cJWC6BbxDs5niGo82" # rips
  ];
}
```

**Declared in:** [nixos/modules/services/misc/radicle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/radicle.nix)
