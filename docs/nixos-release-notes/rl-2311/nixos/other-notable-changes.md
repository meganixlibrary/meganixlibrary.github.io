---
title: "Release 23.11 (“Tapir”, 2023.11/29): NixOS: Other Notable Changes"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-23.11-nixos-notable-changes"
license: "MIT"
part_of: "rl-2311/nixos.md"
---

# Release 23.11 (“Tapir”, 2023.11/29): NixOS: Other Notable Changes

- The new option `system.switch.enable` was added. It is enabled by default. Disabling it makes the system unable to be reconfigured via `nixos-rebuild`. This is of advantage for image based appliances where updates are handled outside the image.

- `services.searx` receives new options for better SearXNG support. This includes options for the built-in rate limiter, bot protection and automatically configuring a local Redis server.

- The iptables firewall module installs the `nixos-firewall-tool` now which allows the user to easily temporarily open ports through the firewall.

- A new option was added to the virtualisation module that enables specifying explicitly named network interfaces in QEMU VMs. The existing `virtualisation.vlans` is still supported for cases where the name of the network interface is irrelevant.

- `services.outline` can be configured to use local filesystem storage now. Previously only S3 storage was possible. This may be set using [services.outline.storage.storageType](../../../nixos-options/services/outline.md#servicesoutlinestoragestoragetype).

- `pkgs.openvpn3` optionally supports systemd-resolved now. `programs.openvpn3` will automatically enable systemd-resolved support if [services.resolved.enable](../../../nixos-options/services/resolved.md#servicesresolvedenable) is set to true.

- The [services.woodpecker-server.environmentFile](../../../nixos-options/services/woodpecker-server.md#serviceswoodpecker-serverenvironmentfile) type was changed to list of paths to be more consistent to the woodpecker-agent module

- `services.matrix-synapse` has new options to configure worker processes for matrix-synapse using [`services.matrix-synapse.workers`](../../../nixos-options/services/matrix-synapse.md#servicesmatrix-synapseworkers). Configuring a local redis server using [`services.matrix-synapse.configureRedisLocally`](../../../nixos-options/services/matrix-synapse.md#servicesmatrix-synapseconfigureredislocally) is also possible now.

- The `services.nginx` module gained a `defaultListen` option at server-level with support for PROXY protocol listeners. Also `proxyProtocol` is exposed in the `services.nginx.virtualHosts.<name>.listen` option now. This it is possible to run PROXY listeners and non-PROXY listeners at a server-level. Refer to [PR #213510](https://github.com/NixOS/nixpkgs/pull/213510/) for more details.

- `services.restic.backups` adds wrapper scripts to your system path now. This wrapper script sets the same environment variables as the service, so restic operations can easily be run from the command line. This behavior can be disabled by setting `createWrapper` to `false`, for each backup configuration.

- `services.prometheus.exporters` has a new exporter to monitor electrical power consumption based on PowercapRAPL sensor called [Scaphandre](https://github.com/hubblo-org/scaphandre). Refer to [PR #239803](https://github.com/NixOS/nixpkgs/pull/239803) for more details.

- The `services.calibre-server` module has new options to configure the `host`, `port`, `auth.enable`, `auth.mode` and `auth.userDb` path. Refer to [PR #216497](https://github.com/NixOS/nixpkgs/pull/216497/) for more details.

- `services.prometheus.exporters` has a new [exporter](https://github.com/hipages/php-fpm_exporter) to monitor PHP-FPM processes. Refer to [PR #240394](https://github.com/NixOS/nixpkgs/pull/240394) for more details.

- `services.github-runner` and `services.github-runners.<name>` gained the option `nodeRuntimes`. This option defaults to `[ "node20" ]`. I.e., the service supports Node.js 20 GitHub Actions only. The list of Node.js versions accepted by `nodeRuntimes` tracks the versions the upstream GitHub Actions runner supports. Refer to [PR #249103](https://github.com/NixOS/nixpkgs/pull/249103) for details.

- `programs.gnupg` has the option `agent.settings` now. This allows setting verbatim config values in `/etc/gnupg/gpg-agent.conf`.

- `dockerTools.buildImage`, `dockerTools.buildLayeredImage` and `dockerTools.streamLayeredImage` use `lib.makeOverridable` now . This allows `dockerTools`-based images to be customized more efficiently at the Nix level.

- `services.influxdb2` supports doing an automatic initial setup and provisioning of users, organizations, buckets and authentication tokens now. Refer to [PR #249502](https://github.com/NixOS/nixpkgs/pull/249502) for more details.

- `wrapHelm` exposes `passthru.pluginsDir` now which can be passed to `helmfile`. For convenience, a top-level package `helmfile-wrapped` has been added, which inherits `passthru.pluginsDir` from `kubernetes-helm-wrapped`. Refer to [PR #217768](https://github.com/NixOS/nixpkgs/issues/217768) for more details.

- The `boot.initrd.network.udhcp.enable` option allows control over DHCP during Stage 1 regardless of what `networking.useDHCP` is set to.

- `networking.nftables` has the option `networking.nftables.table.<table>` now. This creates tables and have them be updated atomically, instead of flushing the ruleset.

- `hardware.nvidia` gained `datacenter` options for enabling NVIDIA Data Center drivers and configuration of NVLink/NVSwitch topologies through `nv-fabricmanager`.

- The new `boot.bcache.enable` option allows completely removing `bcache` mount support. It is enabled by default.

- `security.sudo` provides two extra options now, while not changing the module's default behaviour:

  - `defaultOptions` controls the options used for the default rules;
  - `keepTerminfo` controls whether `TERMINFO` and `TERMINFO_DIRS` are preserved for `root` and the `wheel` group.

- `virtualisation.googleComputeImage` provides a `efi` option to support UEFI booting now.

- CoreDNS may be built with external plugins now. This may be done by overriding `externalPlugins` and `vendorHash` arguments like this:

  ```nix
  {
    services.coredns = {
      enable = true;
      package = pkgs.coredns.override {
        externalPlugins = [
          {
            name = "fanout";
            repo = "github.com/networkservicemesh/fanout";
            version = "v1.9.1";
          }
        ];
        vendorHash = "<SRI hash>";
      };
    };
  }
  ```

  To get the necessary SRI hash, set `vendorHash = "";`. The build will fail and produce the correct `vendorHash` in the error message.

  If you use this feature, updates to CoreDNS may require updating `vendorHash` by following these steps again.

- Using `fusuma` enables the following plugins now: [appmatcher](https://github.com/iberianpig/fusuma-plugin-appmatcher), [keypress](https://github.com/iberianpig/fusuma-plugin-keypress), [sendkey](https://github.com/iberianpig/fusuma-plugin-sendkey), [tap](https://github.com/iberianpig/fusuma-plugin-tap) and [wmctrl](https://github.com/iberianpig/fusuma-plugin-wmctrl).

- The Home Assistant module offers support for installing custom components and lovelace modules now. Available at [`services.home-assistant.customComponents`](../../../nixos-options/services/home-assistant.md#serviceshome-assistantcustomcomponents) and [`services.home-assistant.customLovelaceModules`](../../../nixos-options/services/home-assistant.md#serviceshome-assistantcustomlovelacemodules).

- TeX Live environments can now be built with the new `texlive.withPackages`. The procedure for creating custom TeX packages has been changed. Refer to the [Nixpkgs manual](../../../nixpkgs-manual/languages-frameworks/texlive.md#custom-packages) for more details.

- In `wxGTK32`, the webkit module `wxWebView` has been enabled on all builds. Prior releases only enabled this on Darwin.

- Support for WiFi6 (IEEE 802.11ax) and WPA3-SAE-PK was enabled in the `hostapd` package, along with a significant rework of the hostapd module.

- LXD supports virtual machine instances now to complement the existing container support.

- The `nixos-rebuild` command has been given a `list-generations` subcommand. Refer to `man nixos-rebuild` for more details.

- [`sudo-rs`](https://github.com/memorysafety/sudo-rs/), a reimplementation of `sudo` in Rust, is now supported. An experimental new module `security.sudo-rs` was added. Switching to it (via ` security.sudo-rs.enable = true;`) introduces slight changes in sudo behaviour, due to `sudo-rs`' current limitations:

  - terminfo-related environment variables aren't preserved for `root` and `wheel`;
  - `root` and `wheel` are not given the ability to set (or preserve) arbitrary environment variables.

  **Note:** The `sudo-rs` module only takes configuration through `security.sudo-rs`, and in particular does not automatically use previously-set rules; this could be achieved with `security.sudo-rs.extraRules = security.sudo.extraRules;` for instance.

- There is a new NixOS option when writing NixOS tests `testing.initrdBackdoor`, that enables `backdoor.service` in initrd. Requires `boot.initrd.systemd.enable` to be enabled. Boot will pause in Stage 1 at `initrd.target`, and will listen for commands from the `Machine` python interface, just like Stage 2 normally does. This enables commands to be sent to test and debug Stage 1. Use `machine.switch_root()` to leave Stage 1 and proceed to Stage 2.

- The Linux kernel module `msr` (refer to [`msr(4)`](https://man7.org/linux/man-pages/man4/msr.4.html)), which provides an interface to read and write the model-specific registers (MSRs) of an x86 CPU, can now be configured via `hardware.cpu.x86.msr`.

- The `qemu-vm.nix` module now supports disabling overriding `fileSystems` with `virtualisation.fileSystems`. This enables the user to boot VMs from "external" disk images not created by the qemu-vm module. You can stop the qemu-vm module from overriding `fileSystems` by setting `virtualisation.fileSystems = lib.mkForce { };`.

- When using [split parity files](https://www.snapraid.it/manual#7.1) in `snapraid`, the snapraid-sync systemd service will no longer fail to run.

- `wpa_supplicant`'s configuration file cannot be read by non-root users, and secrets (such as Pre-Shared Keys) can safely be passed via `networking.wireless.environmentFile`.

  The configuration file could previously be read, when `userControlled.enable` (non-default), by users who are in both `wheel` and `userControlled.group` (defaults to `wheel`)
