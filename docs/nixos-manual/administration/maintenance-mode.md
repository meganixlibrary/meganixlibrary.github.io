---
title: "Maintenance Mode"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#sec-maintenance-mode"
license: "MIT"
---

# Maintenance Mode

You can enter rescue mode by running:

```ShellSession
# systemctl rescue
```

This will eventually give you a single-user root shell. Systemd will stop (almost) all system services. To get out of maintenance mode, just exit from the rescue shell.
