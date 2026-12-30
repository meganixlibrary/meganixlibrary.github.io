---
title: "Vault"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Vault"
license: "GFDL-1.3-or-later"
categories: ["Encryption", "Networking", "Authentication"]
revision: 877258
updated: "2026-05-30"
---

# Vault

[Vault](https://www.vaultproject.io/) is a proprietary tool from [HashiCorp](https://www.hashicorp.com/) for securely managing secrets and protecting sensitive data. It provides encryption as a service, access control, and detailed audit logging.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [vault](https://archlinux.org/packages/?name=vault) package.

## Configuration

Vault can be run in [development mode](https://developer.hashicorp.com/vault/docs/concepts/dev-server) for testing or configured as a production server with enhanced security settings. The configuration is defined in a file using the ["Hashicorp Command Language" (HCL)](https://github.com/hashicorp/hcl/blob/main/guide/language_design.rst) format.

### Development mode

For testing, Vault can be run in [development mode](https://developer.hashicorp.com/vault/docs/concepts/dev-server), which starts with an in-memory storage backend and automatically unseals itself.

> **Warning:** Development mode stores all data in memory and does not persist it to disk. All secrets and configurations will be lost upon restart.

To start Vault in development mode, run the following command:

```
$ vault server -dev
```

### Production configuration

To set up a production-ready Vault server, create a configuration file:

```
# mkdir /etc/vault
# touch /etc/vault/config.hcl
```

Then, add your desired configuration settings to `/etc/vault/config.hcl`.

#### Storage configuration

Vault supports multiple storage backends. For a simple file-based backend, use:

```
storage "file" {
    path = "/opt/vault/data"
}
```

For high-availability or heavy usage environments, consider using [consul](https://archlinux.org/packages/?name=consul), [dynamodb](https://aur.archlinux.org/packages/dynamodb/) (AUR), or other supported storage solutions that offer scalability and reliability.

#### Listener configuration

Vault listens on a TCP port for API requests. For basic configurations without TLS, use:

```
listener "tcp" {
    address     = "127.0.0.1:8200"
    tls_disable = "true"
}
```

If TLS is required for secure communication, configure it as follows:

```
listener "tcp" {
    address     = "127.0.0.1:8200"
    tls_disable = "false"
    tls_cert_file = "/etc/vault/vault-cert.pem"
    tls_key_file  = "/etc/vault/vault-key.pem"
}
```

#### UI configuration

To enable the Vault web interface, add:

```
ui = true
```

#### API and cluster addresses

Set the API and cluster addresses for proper networking:

```
api_addr = "http://127.0.0.1:8200"
cluster_addr = "http://127.0.0.1:8201"
```

If using TLS:

```
api_addr = "https://127.0.0.1:8200"
cluster_addr = "https://127.0.0.1:8201"
```

#### Security considerations

By default, Vault locks memory to prevent sensitive data from being swapped to disk. This enhances security by ensuring that secrets do not end up in the swap space, where they could be accessed by unauthorized users or forensic tools.

However, using *mlock* requires ensuring that the system has sufficient memory and allows unlimited memory locking. If the system lacks adequate RAM or has restrictive memory limits, enabling mlock could cause Vault to fail unexpectedly. To safely use mlock, ensure:

- The system has enough free RAM to accommodate Vault’s memory usage.
- The systemd service is configured with:

```
AmbientCapabilities=CAP_IPC_LOCK
LimitMEMLOCK=infinity
```

If your system does not meet these requirements, you may need to disable `mlock`. To do so (not recommended for production environments):

```
disable_mlock = true
```

#### Audit logging configuration

Vault uses audit devices to log client requests and responses for security and troubleshooting purposes. The audit logs help track access patterns, detect anomalies, and ensure compliance.

##### Configuring a file-based audit log

To enable a file-based audit log, configure an audit device in Vault:

```
audit_device "file" {
    path   = "/var/log/vault-audit.log"
    format = "json"
}
```

This will log audit events to `/var/log/vault-audit.log` in JSON format, making it easier to parse and analyze.

To ensure Vault can write to the audit log securely, set the correct permissions:

```
# touch /var/log/vault-audit.log
# chown vault:vault /var/log/vault-audit.log
# chmod 640 /var/log/vault-audit.log
```

##### Other audit devices

Vault supports multiple audit logging backends besides files, For a full list of supported audit devices and advanced configuration options, refer to the [official documentation](https://developer.hashicorp.com/vault/docs/audit).

#### Logging configuration

Vault provides logging capabilities to help monitor its operations, troubleshoot issues, and analyze system behavior. By default, logs are sent to stdout, but they can also be written to a file.

To configure Vault to log to a file, specify the log file path and log level in the configuration:

```
log_file = "/var/log/vault.log"
log_level = "info"
```

To ensure Vault can write logs properly, adjust file permissions:

```
# touch /var/log/vault.log
# chown vault:vault /var/log/vault.log
# chmod 640 /var/log/vault.log
```

#### Example configuration

Below is a complete example combining the above settings:

```
storage "file" {
    path = "/opt/vault/data"
}

listener "tcp" {
    address     = "127.0.0.1:8200"
    tls_disable = "true"
}

ui = true

api_addr = "http://127.0.0.1:8200"
cluster_addr = "http://127.0.0.1:8201"

disable_mlock = true

audit_device "file" {
    path   = "/var/log/vault-audit.log"
    format = "json"
}

log_file = "/var/log/vault.log"
log_level = "info"
```

If using TLS:

```
storage "file" {
    path = "/opt/vault/data"
}

listener "tcp" {
    address     = "127.0.0.1:8200"
    tls_disable = "false"
    tls_cert_file = "/etc/vault/vault-cert.pem"
    tls_key_file  = "/etc/vault/vault-key.pem"
}

ui = true

api_addr = "https://127.0.0.1:8200"
cluster_addr = "https://127.0.0.1:8201"

disable_mlock = true

audit_device "file" {
    path   = "/var/log/vault-audit.log"
    format = "json"
}

log_file = "/var/log/vault.log"
log_level = "info"
```

### Creating the storage directory

```
# mkdir -p /opt/vault/data
# chown -R vault:vault /opt/vault
```

### Running Vault as a systemd service

Optionally, Vault can be run as a [systemd](Systemd.md) service to ensure it starts automatically at boot, restarts upon failure, and integrates well with process management on Linux. This approach is particularly useful in production environments where Vault needs to remain available without manual intervention.

#### Creating the systemd service file

Create a unit file:

`/etc/systemd/system/vault.service`
```
[Unit]
Description=HashiCorp Vault - A secrets management solution
After=network.target

[Service]
User=vault
Group=vault
ProtectSystem=full
ProtectHome=true
PrivateTmp=true
PrivateDevices=true
SecureBits=keep-caps
AmbientCapabilities=CAP_IPC_LOCK
LimitMEMLOCK=infinity
NoNewPrivileges=yes
ExecStart=/usr/bin/vault server -config=/etc/vault/config.hcl
ExecReload=/bin/kill -HUP $MAINPID
KillMode=process
KillSignal=SIGINT
Restart=on-failure
RestartSec=5
TimeoutStopSec=30
ProtectKernelModules=yes
ProtectControlGroups=yes
ReadOnlyPaths=/etc/vault
SystemCallFilter=@system-service
SystemCallFilter=~@privileged

[Install]
WantedBy=multi-user.target
```

Next, [enable/start](Help/Reading.md#control-of-systemd-units) the `vault.service`.

## Usage

### Setting environment variables

Set the environment variable to specify the Vault address. This ensures that Vault commands interact with the correct server instance without requiring the address to be manually specified each time.

```
$ export VAULT_ADDR='http://127.0.0.1:8200'
```

To make this persistent across reboots:

`/etc/environment`
```
VAULT_ADDR='http://127.0.0.1:8200'
```

### Initializing vault

Vault encrypts and protects secrets, requiring an "unsealing" process to decrypt and access them after a restart. When initialized, Vault generates multiple unseal keys, and a minimum threshold of these keys is needed to unseal the Vault. This ensures that no single person has full access, adding an extra layer of security.

To initialize Vault, run:

```
$ vault operator init
```

This will output 5 unseal keys and an initial root token. Save these securely!

### Unseal the vault and login

#### Automatic unsealing

Vault can be configured to auto-unseal using cloud-based KMS services (such as AWS KMS, GCP KMS) or hardware security modules (HSMs). This eliminates the need for manual key entry upon startup. For more info refer to the [official Vault auto-unseal documentation](https://www.vaultproject.io/docs/concepts/seal#auto-unseal).

#### Manual unsealing

For manual unsealing, Vault must be unsealed with at least three different keys:

```
$ vault operator unseal unseal-key-1
$ vault operator unseal unseal-key-2
$ vault operator unseal unseal-key-3
```

#### Login to the vault

```
$ vault login root-token
```

### Accessing the UI

Open http://127.0.0.1:8200 in your browser.

You will see a login screen where you can use your root token to access the Vault UI.
