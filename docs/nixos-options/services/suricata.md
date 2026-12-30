---
title: "services.suricata"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.suricata"
license: "MIT"
options: 77
---

# services.suricata

## `services.suricata.enable`

Whether to enable Suricata.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.enabledSources`

List of sources that should be enabled. Currently sources which require a secret-code are not supported.

**Type:** `list of string`

**Default:**

```nix
[
  "abuse.ch/sslbl-blacklist"
  "abuse.ch/sslbl-c2"
  "abuse.ch/sslbl-ja3"
  "et/open"
  "etnetera/aggressive"
  "stamus/lateral"
  "oisf/trafficid"
  "tgreen/hunting"
  "pawpatrules"
  "ptrules/open"
]
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.package`

The suricata package to use.

**Type:** `package`

**Default:**

```nix
pkgs.suricata
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.disabledRules`

List of matchers specifying which rules should be disabled. These can be raw SID numbers or something like "group:emerging-coinminer.rules".

**Type:** `list of string`

**Default:**

```nix
[
  "2270000"
  "2270001"
  "2270002"
  "2270003"
  "2270004"
  "2270005"
  "2270006"
  "2270007"
]
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.dropRules`

List of matchers specifying which rules should be converted to drop rules. These can be raw SID numbers or something like "group:emerging-coinminer.rules".

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "2274852" "4327876" "902244405" ]
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.reloadOnRulesetUpdate`

Whether to reload Suricata if it is running after an automated ruleset update. This is a blocking reload, and may take some time depending on the number of rules and computational power of the host.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings`

Suricata settings

**Type:** `open submodule of (YAML 1.1 value)`

**Example:**

```nix
vars.address-groups.HOME_NET = "192.168.178.0/24";
outputs = [
  {
    fast = {
      enabled = true;
      filename = "fast.log";
      append = "yes";
    };
  }
  {
    eve-log = {
      enabled = true;
      filetype = "regular";
      filename = "eve.json";
      community-id = true;
      types = [
        {
          alert.tagged-packets = "yes";
        }
      ];
    };
  }
];
af-packet = [
  {
    interface = "eth0";
    cluster-id = "99";
    cluster-type = "cluster_flow";
    defrag = "yes";
  }
  {
    interface = "default";
  }
];
af-xdp = [
  {
    interface = "eth1";
  }
];
dpdk.interfaces = [
  {
    interface = "eth2";
  }
];
pcap = [
  {
    interface = "eth3";
  }
];
app-layer.protocols = {
  telnet.enabled = "yes";
  dnp3.enabled = "yes";
  modbus.enabled = "yes";
};
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.af-packet`

Linux high speed capture support.

**Type:** `null or (list of (open submodule of (YAML 1.1 value)))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.af-packet.*.interface`

af-packet capture interface, see [upstream docs reagrding tuning](https://docs.suricata.io/en/latest/performance/tuning-considerations.html#af-packet).

**Type:** `string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.af-xdp`

Linux high speed af-xdp capture support, see [docs/capture-hardware/af-xdp](https://docs.suricata.io/en/suricata-7.0.3/capture-hardware/af-xdp.html).

**Type:** `null or (list of (open submodule of (YAML 1.1 value)))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.af-xdp.*.interface`

af-xdp capture interface, see [upstream docs](https://docs.suricata.io/en/latest/capture-hardware/af-xdp.html).

**Type:** `string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.app-layer`

app-layer configuration, see [upstream docs](https://docs.suricata.io/en/latest/rules/app-layer.html).

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.app-layer.error-policy`

The error-policy setting applies to all app-layer parsers. Values can be "drop-flow", "pass-flow", "bypass", "drop-packet", "pass-packet", "reject" or "ignore" (the default).

**Type:** `one of "drop-flow", "pass-flow", "bypass", "drop-packet", "pass-packet", "reject", "ignore"`

**Default:**

```nix
"ignore"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.app-layer.protocols`

app-layer protocols, see [upstream docs](https://docs.suricata.io/en/latest/rules/app-layer.html).

**Type:** `null or (attribute set of (open submodule of (YAML 1.1 value)))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.app-layer.protocols.<name>.enabled`

The option "enabled" takes 3 values - "yes", "no", "detection-only". "yes" enables both detection and the parser, "no" disables both, and "detection-only" enables protocol detection only (parser disabled).

**Type:** `one of "yes", "no", "detection-only"`

**Default:**

```nix
"no"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.classification-file`

Suricata classification configuration file.

**Type:** `string`

**Default:**

```nix
"/var/lib/suricata/rules/classification.config"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.default-log-dir`

The default logging directory. Any log or output file will be placed here if it's not specified with a full path name. This can be overridden with the -l command line parameter.

**Type:** `string`

**Default:**

```nix
"/var/log/suricata"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.default-rule-path`

Path in which suricata-update managed rules are stored by default.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/suricata/rules"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.dpdk`

Data Plane Development Kit is a framework for fast packet processing in data plane applications running on a wide variety of CPU architectures. DPDK's Environment Abstraction Layer (EAL) provides a generic interface to low-level resources. It is a unique way how DPDK libraries access NICs. EAL creates an API for an application to access NIC resources from the userspace level. In DPDK, packets are not retrieved via interrupt handling. Instead, the application polls the NIC for newly received packets.

DPDK allows the user space application to directly access memory where the NIC stores the packets. As a result, neither DPDK nor the application copies the packets for the inspection. The application directly processes packets via passed packet descriptors. See [docs/capture-hardware/dpdk](https://docs.suricata.io/en/suricata-7.0.7/capture-hardware/dpdk.html) and [docs/configuration/suricata-yaml.html#data-plane-development-kit-dpdk](https://docs.suricata.io/en/suricata-7.0.7/configuration/suricata-yaml.html#data-plane-development-kit-dpdk).

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.dpdk.eal-params.proc-type`

dpdk eal-params.proc-type, see [data plane development kit docs](https://doc.dpdk.org/guides/linux_gsg/linux_eal_parameters.html#multiprocessing-related-options).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.dpdk.interfaces`

See upstream docs: [docs/capture-hardware/dpdk](https://docs.suricata.io/en/suricata-7.0.7/capture-hardware/dpdk.html) and [docs/configuration/suricata-yaml.html#data-plane-development-kit-dpdk](https://docs.suricata.io/en/suricata-7.0.7/configuration/suricata-yaml.html#data-plane-development-kit-dpdk).

**Type:** `null or (list of (open submodule of (YAML 1.1 value)))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.dpdk.interfaces.*.interface`

See upstream docs: [docs/capture-hardware/dpdk](https://docs.suricata.io/en/suricata-7.0.7/capture-hardware/dpdk.html) and [docs/configuration/suricata-yaml.html#data-plane-development-kit-dpdk](https://docs.suricata.io/en/suricata-7.0.7/configuration/suricata-yaml.html#data-plane-development-kit-dpdk).

**Type:** `string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.exception-policy`

Define a common behavior for all exception policies. In IPS mode, the default is drop-flow. For cases when that's not possible, the engine will fall to drop-packet. To fallback to old behavior (setting each of them individually, or ignoring all), set this to ignore. All values available for exception policies can be used, and there is one extra option: auto - which means drop-flow or drop-packet (as explained above) in IPS mode, and ignore in IDS mode. Exception policy values are: drop-packet, drop-flow, reject, bypass, pass-packet, pass-flow, ignore (disable).

**Type:** `one of "auto", "drop-packet", "drop-flow", "reject", "bypass", "pass-packet", "pass-flow", "ignore"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.host-mode`

If the Suricata box is a router for the sniffed networks, set it to 'router'. If it is a pure sniffing setup, set it to 'sniffer-only'. If set to auto, the variable is internally switched to 'router' in IPS mode and 'sniffer-only' in IDS mode. This feature is currently only used by the reject\* keywords.

**Type:** `one of "router", "sniffer-only", "auto"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.includes`

Files to include in the suricata configuration. See [docs/configuration/suricata-yaml](https://docs.suricata.io/en/suricata-7.0.3/configuration/suricata-yaml.html) for available options.

**Type:** `null or (list of absolute path)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.default-log-format`

The default output format. Optional parameter, should default to something reasonable if not provided. Can be overridden in an output section. You can leave this out to get the default.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.default-log-level`

The default log level: can be overridden in an output section. Note that debug level logging will only be emitted if Suricata was compiled with the --enable-debug configure option.

**Type:** `one of "error", "warning", "notice", "info", "perf", "config", "debug"`

**Default:**

```nix
"notice"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.default-output-filter`

A regex to filter output. Can be overridden in an output section. Defaults to empty (no filter).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.console.enable`

Whether to enable logging to console.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.file.enable`

Whether to enable logging to file.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.file.filename`

Filename of the logfile.

**Type:** `string`

**Default:**

```nix
"suricata.log"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.file.format`

Logformat for logs written to the logfile.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.file.level`

Loglevel for logs written to the logfile.

**Type:** `one of "error", "warning", "notice", "info", "perf", "config", "debug"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.file.type`

Type of logfile.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.syslog.enable`

Whether to enable logging to syslog.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.syslog.facility`

Facility to log to.

**Type:** `string`

**Default:**

```nix
"local5"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.syslog.format`

Logformat for logs send to syslog.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.outputs.syslog.type`

Type of logs send to syslog.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.logging.stacktrace-on-signal`

Requires libunwind to be available when Suricata is configured and built. If a signal unexpectedly terminates Suricata, displays a brief diagnostic message with the offending stacktrace if enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.outputs`

Configure the type of alert (and other) logging you would like.

Valid values for \<NAME> are e. g. `fast`, `eve-log`, `syslog`, `file-store`, ...

- `fast`: a line based alerts log similar to Snort's fast.log
- `eve-log`: Extensible Event Format (nicknamed EVE) event log in JSON format

For more details regarding the configuration, checkout the shipped suricata.yaml

```shell
nix-shell -p suricata yq coreutils-full --command 'yq < $(dirname $(which suricata))/../etc/suricata/suricata.yaml'
```

and the [suricata documentation](https://docs.suricata.io/en/latest/output/index.html).

**Type:** `null or (list of attribute set of (open submodule of (YAML 1.1 value)))`

**Default:**

```nix
null
```

**Example:**

```nix
[
  {
    fast = {
      enabled = "yes";
      filename = "fast.log";
      append = "yes";
    };
  }
  {
    eve-log = {
      enabled = "yes";
      filetype = "regular";
      filename = "eve.json";
      community-id = true;
      types = [
        {
          alert.tagged-packets = "yes";
        }
      ];
    };
  }
];
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.outputs.*.<name>.enabled`

Whether to enable \<NAME>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.pcap`

Cross platform libpcap capture support.

**Type:** `null or (list of (open submodule of (YAML 1.1 value)))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.pcap.*.interface`

pcap capture interface, see [upstream docs](https://docs.suricata.io/en/latest/manpages/suricata.html).

**Type:** `string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.pcap-file.checksum-checks`

Possible values are:

- yes: checksum validation is forced
- no: checksum validation is disabled
- auto: Suricata uses a statistical approach to detect when checksum off-loading is used. (default) Warning: 'checksum-validation' must be set to yes to have checksum tested.

**Type:** `one of "yes", "no", "auto"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.plugins`

Plugins -- Experimental -- specify the filename for each plugin shared object.

**Type:** `null or (list of absolute path)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.reference-config-file`

Suricata reference configuration file.

**Type:** `string`

**Default:**

```nix
"\${config.services.suricata.package}/etc/suricata/reference.config"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.rule-files`

Files to load suricata-update managed rules, relative to 'default-rule-path'.

**Type:** `list of string`

**Default:**

```nix
[
  "suricata.rules"
]
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.run-as.group`

Run Suricata with a specific group-id.

**Type:** `string`

**Default:**

```nix
"suricata"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.run-as.user`

Run Suricata with a specific user-id.

**Type:** `string`

**Default:**

```nix
"suricata"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.stats`

Engine statistics such as packet counters, memory use counters and others can be logged in several ways. A separate text log 'stats.log' and an EVE record type 'stats' are enabled by default.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.stats.enable`

Whether to enable suricata global stats.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.stats.decoder-events`

Add decode events to stats

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.stats.decoder-events-prefix`

Decoder event prefix in stats. Has been 'decoder' before, but that leads to missing events in the eve.stats records.

**Type:** `string`

**Default:**

```nix
"decoder.event"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.stats.interval`

The interval field (in seconds) controls the interval at which stats are updated in the log.

**Type:** `string`

**Default:**

```nix
"8"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.stats.stream-events`

Add stream events as stats.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.threshold-file`

Suricata threshold configuration file.

**Type:** `string`

**Default:**

```nix
"\${config.services.suricata.package}/etc/suricata/threshold.config"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.unix-command`

Unix command socket that can be used to pass commands to Suricata. An external tool can then connect to get information from Suricata or trigger some modifications of the engine. Set enabled to yes to activate the feature. In auto mode, the feature will only be activated in live capture mode. You can use the filename variable to set the file name of the socket.

**Type:** `null or (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.unix-command.enabled`

Enable unix-command socket.

**Type:** `boolean or value "auto" (singular enum)`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.unix-command.filename`

Filename for unix-command socket.

**Type:** `absolute path`

**Default:**

```nix
"/run/suricata/suricata-command.socket"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars`

Variables to be used within the suricata rules.

**Type:** `null or (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups`

The address group variables for suricata, if not defined the default value of suricata (see example) will be used. Your settings will extend the predefined values in example.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  AIM_SERVERS = "$EXTERNAL_NET";
  DC_SERVERS = "$HOME_NET";
  DNP3_CLIENT = "$HOME_NET";
  DNP3_SERVER = "$HOME_NET";
  DNS_SERVERS = "$HOME_NET";
  ENIP_CLIENT = "$HOME_NET";
  ENIP_SERVER = "$HOME_NET";
  EXTERNAL_NET = "!$HOME_NET";
  HOME_NET = "[192.168.0.0/16,10.0.0.0/8,172.16.0.0/12]";
  HTTP_SERVERS = "$HOME_NET";
  MODBUS_CLIENT = "$HOME_NET";
  MODBUS_SERVER = "$HOME_NET";
  SMTP_SERVERS = "$HOME_NET";
  SQL_SERVERS = "$HOME_NET";
  TELNET_SERVERS = "$HOME_NET";
}
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.AIM_SERVERS`

AIM_SERVERS variable.

**Type:** `unspecified value`

**Default:**

```nix
"$EXTERNAL_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.DC_SERVERS`

DC_SERVERS variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.DNP3_CLIENT`

DNP3_CLIENT variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.DNP3_SERVER`

DNP3_SERVER variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.DNS_SERVERS`

DNS_SERVERS variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.ENIP_CLIENT`

ENIP_CLIENT variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.ENIP_SERVER`

ENIP_SERVER variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.EXTERNAL_NET`

EXTERNAL_NET variable.

**Type:** `unspecified value`

**Default:**

```nix
"!$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.HOME_NET`

HOME_NET variable.

**Type:** `unspecified value`

**Default:**

```nix
"[192.168.0.0/16,10.0.0.0/8,172.16.0.0/12]"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.HTTP_SERVERS`

HTTP_SERVERS variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.MODBUS_CLIENT`

MODBUS_CLIENT variable

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.MODBUS_SERVER`

MODBUS_SERVER variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.SMTP_SERVERS`

SMTP_SERVERS variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.SQL_SERVERS`

SQL_SERVERS variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.address-groups.TELNET_SERVERS`

TELNET_SERVERS variable.

**Type:** `unspecified value`

**Default:**

```nix
"$HOME_NET"
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)

## `services.suricata.settings.vars.port-groups`

The port group variables for suricata.

**Type:** `null or (attribute set of string)`

**Default:**

```nix
{
  DNP3_PORTS = "20000";
  FILE_DATA_PORTS = "[$HTTP_PORTS,110,143]";
  FTP_PORTS = "21";
  GENEVE_PORTS = "6081";
  HTTP_PORTS = "80";
  MODBUS_PORTS = "502";
  ORACLE_PORTS = "1521";
  SHELLCODE_PORTS = "!80";
  SSH_PORTS = "22";
  TEREDO_PORTS = "3544";
  VXLAN_PORTS = "4789";
}
```

**Declared in:** [nixos/modules/services/networking/suricata/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/suricata/default.nix)
