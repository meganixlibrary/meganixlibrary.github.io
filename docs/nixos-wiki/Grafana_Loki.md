---
title: "Grafana Loki"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Grafana_Loki"
license: "MIT"
updated: "2025-08-03"
revision: 23895
categories: ["Applications", "Server", "Web Applications"]
---

# Grafana Loki

**[Grafana Loki](https://grafana.com/docs/loki/latest/)** is a log aggregation system. *"Like [Prometheus](Prometheus.md), but for logs."*

| Grafana Loki | *Log aggregation system Application* |
|---|---|
| **Developer(s)** | Grafana Labs |
| **Status** | Active |
| **Language(s)** | Go and TypeScript |
| **License** | GNU Affero General Public License v3.0 only |
| **GitHub** | [grafana/loki](https://www.github.com/grafana/loki) |
| **Documentation** | <https://grafana.com/docs/loki/latest/> |

## Usage

You can configure Loki with [`services.loki`](https://search.nixos.org/options?show=services.loki), and pass settings with either a YAML file in `configFile`, or a Nix attribute set in `configuration`.

`/etc/nixos/configuration.nix`
```nix
{
   services.loki = {
      enable = true;

      configuration = {
        auth_enabled = false;
        server.http_listen_port = 3100;

        # etc.
      };

      # or alternatively
      #configFile = ./loki-config.yaml;
   };
}
```

## See also

- [Grafana](Grafana.md), the main project of Grafana Labs.
- [Prometheus](Prometheus.md), the equivalent of Loki for metrics.
- [How to Setup Prometheus, Grafana and Loki on NixOS](https://xeiaso.net/blog/prometheus-grafana-loki-nixos-2020-11-20)
- [Configuration examples](https://grafana.com/docs/loki/latest/configure/examples/configuration-examples/)
