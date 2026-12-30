---
title: "JupyterHub"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/JupyterHub"
license: "GFDL-1.3-or-later"
categories: ["Science", "Servers"]
revision: 860842
updated: "2026-01-12"
---

# JupyterHub

[JupyterHub](https://jupyterhub.readthedocs.io/) is a multi-user web server for [Jupyter](Jupyter.md) notebooks. It consists of four subsystems:

1. The main hub process.
2. [Authenticators](JupyterHub.md#authenticators) which authenticate users.
3. [Spawners](JupyterHub.md#spawners) which start and monitor a single-user server for each connected user.
4. An HTTP proxy which receives incoming requests and routes them to either the hub or the appropriate single-user server.

See the [technical overview](https://jupyterhub.readthedocs.io/en/stable/reference/technical-overview.html) in the JupyterHub documentation for more details.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [jupyterhub](https://aur.archlinux.org/packages/jupyterhub/) (AUR) package. In most cases you will also need to install the [jupyter-notebook](https://archlinux.org/packages/?name=jupyter-notebook) package (some more advanced [spawners](JupyterHub.md#spawners) may not require it). The [jupyterlab](https://archlinux.org/packages/?name=jupyterlab) package can also be installed to make the [JupyterLab](https://jupyterlab.readthedocs.io/) interface available.

## Running

[Start/enable](Help/Reading.md#control-of-systemd-units) `jupyterhub.service`. With the default configuration you can access the hub by going to 127.0.0.1:8000 in your browser.

## Configuration

The JupyterHub configuration file is located at `/etc/jupyterhub/jupyterhub_config.py`. This is a Python script which modifies the configuration object `c`. The configuration file provided by the package shows the available configuration options and their default values.

Any relative paths in the configuration are resolved from the working directory that the hub is run from. The systemd service provided by the package uses `/etc/jupyterhub` as the working directory. This means, for example, that the default database URL `c.JupyterHub.db_url = 'sqlite:///jupyterhub.sqlite'` corresponds to the file `/etc/jupyterhub/jupyterhub.sqlite`.

All configuration options can be overridden on the command line. For example, the configuration file setting `c.Application.show_config = True` could instead be set with the command line flag `--Application.show_config=True`. Note that the provided systemd service uses the command line to explicitly set the `c.JupyterHub.pid_file` and `c.ConfigurableHTTPProxy.pid_file` values to a suitable runtime directory so any values for them in the configuration file will be ignored.

## Authenticators

Authenticators control access to the hub and the single-user servers. The [authenticators section](https://jupyterhub.readthedocs.io/en/stable/reference/authenticators.html) of the documentation contains details about how authenticators work and how to write a custom authenticator. The [authenticators wiki page](https://github.com/jupyterhub/jupyterhub/wiki/Authenticators) has a list of authenticators; some of these are packaged and are described below.

Note that user status is stored in cookies, encrypted by the [cookie secret](https://jupyterhub.readthedocs.io/en/stable/tutorial/getting-started/security-basics.html#cookie-secret). If you switch to a different authenticator, or modify the settings of your chosen authenticator so that the list of allowed users might change, you should change the cookie secret. This logs out all current users and forces them to re-authenticate with your new settings. This can be performed by deleting the cookie secret file and restarting the hub which will automatically generate a new secret. With the default configuration, the cookie secret is stored at `/etc/jupyterhub/jupyterhub_cookie_secret`.

### PAM authenticator

The PAM authenticator uses [PAM](PAM.md) to allow local users to log in to the hub. It is included with JupyterHub and is the default authenticator. Using it requires the hub to have read permissions to `/etc/shadow` (which contains hashed versions of user passwords) in order to authenticate users. By default `/etc/shadow` is owned by root and has [file permissions](Users_and_groups.md#permissions-and-ownership) of `-rw------`, so running the hub as root will meet this requirement. [Some sources](https://fedoraproject.org/wiki/Features/LowerProcessCapabilities) advocate removing all permissions from `/etc/shadow` so it cannot be read by compromised daemons, and granting processes which require access the `DAC_OVERRIDE` [capability](Capabilities.md). If your `/etc/shadow` is set up like this, create a [drop-in file](Systemd.md#drop-in-files) for the service to grant this capability to JupyterHub:

`/etc/systemd/system/jupyterhub.service.d/override.conf`
```
[Service]
CapabilityBoundingSet=CAP_DAC_OVERRIDE
```

The PAM authenticator relies on the Python package [pamela](https://github.com/minrk/pamela). For basic troubleshooting this can be tested on the commandline. To attempt authentication as user `testuser`, run the following command:

```
# python -m pamela -a testuser
```

(If you run JupyterHub as a non-root user, run the command as that user instead of root). If the authentication succeeds, no output will be printed. If it failed an error message will be printed.

#### PAM authentication as non-root user

If you run JupyterHub as a non-root user, you will need to give that user read permissions to the shadow file. The [method recommended by the JupyterHub documentation](https://jupyterhub.readthedocs.io/en/stable/reference/config-sudo.html#enable-pam-for-non-root) is to create a `shadow` group, make the shadow file readable by this group, and add the JupyterHub user to this group.

> **Warning:** This allows read-only access to the hashed passwords in `/etc/shadow` to anybody running code as the JupyterHub user. Note that each single-user server is run under their own account and so code executed in those servers will not have access. Also note that a security exploit in JupyterHub would allow the same access to the hashed passwords if JupyterHub was being run as root.

Creating the group, modifying the shadow file permissions and adding the user `jupyterhub` to the group can be accomplished with the following four commands:

```
# groupadd shadow
# chgrp shadow /etc/shadow
# chmod g+r /etc/shadow
# usermod -aG shadow jupyterhub
```

## Spawners

Spawners are responsible for starting and monitoring each user's notebook server. The [spawners section of the documentation](https://jupyterhub.readthedocs.io/en/stable/reference/spawners.html) contains more details about how they work and how to write a custom spawner. The [spawners wiki page](https://github.com/jupyterhub/jupyterhub/wiki/Spawners) has a list of spawners; some of these are packaged and are described below.

### LocalProcessSpawner

This is the default spawner included with JupyterHub. It runs each single-user server in a separate local process under their [user account](Users_and_groups.md) (this means each JupyterHub user must correspond to a local user account). It also requires JupyterHub to be run as root so it can spawn the processes under the different user accounts. The [jupyter-notebook](https://archlinux.org/packages/?name=jupyter-notebook) package must be installed for this spawner to work.

### SudoSpawner

The [SudoSpawner](https://github.com/jupyterhub/sudospawner) uses an intermediate process created with [sudo](Sudo.md) to spawn the single-user servers. This allows the JupyterHub process to be [run as a non-root user](JupyterHub.md#running-as-non-root-user). To use it install the [jupyterhub-sudospawner](https://aur.archlinux.org/packages/jupyterhub-sudospawner/) (AUR) package.

To use it, [create a system user account](Users_and_groups.md) (the following assumes the account is named `jupyterhub`) and a group whose membership will define which users can access the hub (here assumed to be called `jupyterhub-users`). First, we have to configure sudo to allow the `jupyterhub` user to spawn a server without a password. Create a [drop-in sudo configuration file](Sudo.md) with [visudo](Sudo.md#using-visudo):

`# visudo -f /etc/sudoers.d/jupyterhub-sudospawner`
```
# The command the hub is allowed to run.
Cmnd_Alias SUDOSPAWNER_CMD = /usr/bin/sudospawner

# Allow the jupyterhub user to run this command on behalf of anybody
# in the jupyterhub-users group.
jupyterhub ALL=(%jupyterhub-users) NOPASSWD:SUDOSPAWNER_CMD
```

The default service file runs the hub as root. It also applies a number of hardening options to the service to restrict its capabilities. This hardening prevents sudo from working; to allow it, the `NoNewPrivileges` service option (plus any other options which implicitly set it, see [systemd.exec(5)](https://man.archlinux.org/man/systemd.exec.5) for a list of service options) needs to be off. Create a [drop-in file](Systemd.md#drop-in-files) to run the hub using the `jupyterhub` user instead:

`/etc/systemd/system/jupyterhub.service.d/override.conf`
```
[Service]
User=jupyterhub
Group=jupyterhub

# Required for sudo.
NoNewPrivileges=false

# Setting the following would implicitly set NoNewPrivileges.
PrivateDevices=false
ProtectKernelTunables=false
ProtectKernelModules=false
LockPersonality=false
RestrictRealtime=false
RestrictSUIDGID=false
SystemCallFilter=
SystemCallArchitectures=
```

If you have previously run the hub as the root user, you will need to [change the ownership](File_permissions_and_attributes.md#changing-ownership) of the user database and [cookie secret](https://jupyterhub.readthedocs.io/en/stable/tutorial/getting-started/security-basics.html#cookie-secret) files:

```
# chown jupyterhub:jupyterhub /etc/jupyterhub/{jupyterhub_cookie_secret,jupyterhub.sqlite}
```

If you are using the PAMAuthenticator, you will need to [configure your system to allow it to work as a non-root user](JupyterHub.md#pam-authentication-as-non-root-user).

Finally, edit the JupyterHub configuration and change the spawner class to SudoSpawner:

`/etc/jupyterhub/jupyterhub_config.py`
```
c.JupyterHub.spawner_class='sudospawner.SudoSpawner'
```

To give a user access to the hub, add them to the `jupyterhub-users` group:

```
# usermod -aG jupyterhub-users <username>
```

### systemdspawner

The [systemdspawner](https://github.com/jupyterhub/systemdspawner) uses [systemd](Systemd.md) to manage each user's notebook which allows configuring resource limitations, better process isolation and sandboxing, and dynamically allocated users. To use it install the [jupyterhub-systemdspawner](https://aur.archlinux.org/packages/jupyterhub-systemdspawner/) (AUR) package and set the spawner class in the configuration file:

`/etc/jupyterhub/jupyterhub_config.py`
```
c.JupyterHub.spawner_class = 'systemdspawner.SystemdSpawner'
```

Note that as per [systemdspawner's readme](https://github.com/jupyterhub/systemdspawner/blob/master/README.md#root-access) using it currently requires JupyterHub to be run as root.

## Services

A [JupyterHub service](https://jupyterhub.readthedocs.io/en/stable/getting-started/services-basics.html) is defined as a process which interacts with the Hub through its API. Services can either be run by the hub or as standalone processes.

### Idle culler

The [idle culler](https://github.com/jupyterhub/jupyterhub-idle-culler) service can be used to automatically shut down idle single-user servers. To use it, install the [jupyterhub-idle-culler](https://aur.archlinux.org/packages/jupyterhub-idle-culler/) (AUR) package. To run the service through the hub, add a service description to the `c.JupyterHub.services` configuration variable:

`/etc/jupyterhub/jupyterhub_config.py`
```
import sys
c.JupyterHub.services = [
    {
        'name': 'idle-culler',
        'admin': True,
        'command': [
            sys.executable,
            '-m', 'jupyterhub_idle_culler',
            '--timeout=3600'
        ],
    }
]
```

See the service documentation or the output of `python -m jupyterhub_idle_culler --help` for a description of command-line options and details of how to run the service as a standalone process.

## Tips and tricks

### Running as non-root user

By default, the main hub process is run as the root user (the individual user servers are run under the corresponding local user as set by the spawner). To run as a non-root user, you need to use the [SudoSpawner](JupyterHub.md#sudospawner) (the other spawners listed above require running as root). If you are using the PAM authenticator, you will also need to [configure it for a non-root user](JupyterHub.md#pam-authentication-as-non-root-user).

### Using a reverse proxy

A reverse proxy can be used to redirect external requests to the JupyterHub instance. This can be useful if you want to serve multiple sites from one machine, or use an existing server to handle [SSL](Transport_Layer_Security.md). The [using a reverse proxy](https://jupyterhub.readthedocs.io/en/stable/reference/config-proxy.html) section of the JupyterHub documentation has example configuration for using either [nginx](Nginx.md) or [Apache](Apache_HTTP_Server.md) as a reverse proxy.

> **Note:** This does not replace the proxy component of JupyterHub which is responsible for routing requests to either the main hub or the single-user servers. Rather, the reverse proxy passes external requests to the JupyterHub proxy.

### Proxy other web services

The Jupyter Server Proxy extension allows you to run other web services such as Code Server or RStudio alongside JupyterHub and provide authenticated web access to them. To use it, install [python-jupyter-server-proxy](https://aur.archlinux.org/packages/python-jupyter-server-proxy/) (AUR) and configure it with the `/etc/jupyter/jupyter_notebook_config.py` file. For instance, to proxy [code-server](https://aur.archlinux.org/packages/code-server/) (AUR):

`/etc/jupyter/jupyter_notebook_config.py`
```
c.ServerProxy.servers = {
  'code-server': {
    'command': [
      'code-server',
        '--auth=none',
        '--disable-telemetry',
        '--disable-update-check',
        '--bind-addr=localhost:{port}',
        '--user-data-dir=.config/Code - OSS/',
        '--extensions-dir=.vscode-oss/extensions/'
    ],
    'timeout': 20,
    'launcher_entry': {
      'title': 'VS Code'
    }
  }
}
```

See the [documentation](https://jupyter-server-proxy.readthedocs.io/en/latest/) for more details about configuring the Jupyter Server Proxy.

### Access to GPUs

If you receive errors when accessing GPUs (for instance, if `nvidia-smi` reports it cannot communicate with the NVIDIA driver), you must consider the hardening that is shipped with the JupyterHub [systemd unit file](https://aur.archlinux.org/cgit/aur.git/tree/jupyterhub.service?h=jupyterhub). To allow access to GPUs (and other hardware) broadly, you can add this to a [drop-in file](Systemd.md#drop-in-files):

`/etc/systemd/system/jupyterhub.service.d/override.conf`
```
[Service]
PrivateDevices=false
```
