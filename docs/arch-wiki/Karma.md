---
title: "Karma"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Karma"
license: "GFDL-1.3-or-later"
categories: ["Network monitoring", "Web applications"]
revision: 739656
updated: "2022-08-01"
---

# Karma

[Karma](https://karma-dashboard.io/) is an alert dashboard for [Alertmanager](Prometheus.md#alerting). It allows the aggregation and deduplication of alerts, as well as the possibility of silencing alerts.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [karma-dashboard](https://aur.archlinux.org/packages/karma-dashboard/) (AUR) or [karma-dashboard-bin](https://aur.archlinux.org/packages/karma-dashboard-bin/) (AUR) package.

## Configuration

Karma configuration is done by editing `/etc/karma/karma.yml` and [starting](Help/Reading.md#control-of-systemd-units) `karma.service`.

### Changing alertmanager protocol, address and port

The default configuration assumes that *alertmanager* runs on `http://localhost:9093`. Change the `uri` parameter to match your configuration.

`/etc/karma/karma.yml`
```
alertmanager:
  interval: 1m
  servers:
    - name: production
      uri: ALERTMANAGER_PROTOCOL://ALERTMANAGER_ADDRESS:ALERTMANAGER_PORT/
      timeout: 20s
      proxy: false
      readonly: true
```

> **Note:** Supported *ALERTMANAGER_PROTOCOL* values are `http` and `https`.

### Changing listening address and port

You may want to change the default address and port on which karma listens. To do so, edit `/etc/karma/karma.yml` and add the following parameters:

`/etc/karma/karma.yml`
```
listen:
  address: KARMA_ADDRESS
  port: KARMA_PORT
```

> **Note:** More configuration parameters can be found in [upstream documentation](https://github.com/prymitive/karma/blob/main/docs/CONFIGURATION.md).

## Starting karma

After [starting](Help/Reading.md#control-of-systemd-units) and [enabling](Help/Reading.md#control-of-systemd-units) `karma.service`, the application can be reached *via* HTTP on `localhost:8080` by default.

## See also

- [Karma official page](https://karma-dashboard.io/)
- [Karma Github page](https://github.com/prymitive/karma)
