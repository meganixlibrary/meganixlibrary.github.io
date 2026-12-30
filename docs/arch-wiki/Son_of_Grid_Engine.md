---
title: "Son of Grid Engine"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Son_of_Grid_Engine"
license: "GFDL-1.3-or-later"
categories: ["Distributed computing"]
revision: 713751
updated: "2022-01-26"
---

# Son of Grid Engine

The [Son of Grid Engine](https://arc.liv.ac.uk/trac/SGE) is a community project to continue Sun's old gridengine, which was a grid computing computer cluster software system (otherwise known as a batch-queuing system).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [sge](https://aur.archlinux.org/packages/sge/) (AUR) package for both qmaster and execution host.

## Configuration

### Qmaster host configuration

Use the `install_qmaster` script to do the qmaster host configuration.

```
# cd /opt/sge && ./install_qmaster
```

You can then [start/enable](Help/Reading.md#control-of-systemd-units) `sgemaster@your_sge_cell_name.service`

### Execution host configuration

Before the execution host configuration, you need to configure your execution host as an administrative host on the qmaster host.

```
# source /opt/sge/your_sge_cell_name/common/settings.sh
# qconf -ah your_execution_host_name
```

Then put the sge cell directory from the qmaster host, `/opt/sge/your_sge_cell_name`, under the same path on your execution host.

Now use the `install_execd` script to do the execution host configuration.

```
# cd /opt/sge && ./install_execd
```

You can then [start/enable](Help/Reading.md#control-of-systemd-units) `sgeexecd@your_sge_cell_name.service`

After configuration, you can remove your execution host from the administrative host list.

```
# qconf -dh your_execution_host_name
```
