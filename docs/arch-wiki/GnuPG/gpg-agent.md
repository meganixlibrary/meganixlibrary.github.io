---
title: "GnuPG: gpg-agent"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG#gpg-agent"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
part_of: "GnuPG.md"
---

# GnuPG: gpg-agent

> **This article or section needs expansion.** **Reason:** Document `keyboxd.socket` and `keyboxd.service`.[\[6\]](https://gitlab.archlinux.org/archlinux/packaging/packages/gnupg/-/commit/1551c66631a28501a677d16d5fef9a37fadf2b95) (Discuss in [Talk:GnuPG](https://wiki.archlinux.org/title/Talk:GnuPG))

*gpg-agent* is mostly used as daemon to request and cache the password for the keychain. This is useful if GnuPG is used from an external program like a mail client. [gnupg](https://archlinux.org/packages/?name=gnupg) comes with [systemd user](../Systemd/User.md) sockets which are enabled by default. These sockets are `gpg-agent.socket`, `gpg-agent-extra.socket`, `gpg-agent-browser.socket`, `gpg-agent-ssh.socket`, and `dirmngr.socket`.

- The main `gpg-agent.socket` is used by *gpg* to connect to the *gpg-agent* daemon.
- The intended use for the `gpg-agent-extra.socket` on a local system is to set up a Unix domain socket forwarding from a remote system. This enables to use *gpg* on the remote system without exposing the private keys to the remote system. See [gpg-agent(1)](https://man.archlinux.org/man/gpg-agent.1) for details.
- The `gpg-agent-browser.socket` allows web browsers to access the *gpg-agent* daemon.
- The `gpg-agent-ssh.socket` can be used by [SSH](../Secure_Shell.md) to cache [SSH keys](../SSH_keys.md) added by the *ssh-add* program. See [#SSH agent](gpg-agent.md#ssh-agent) for the necessary configuration.
- The `dirmngr.socket` starts a GnuPG daemon handling connections to keyservers.

> **Note:** If you use non-default [GnuPG home directory](configuration.md#home-directory), you will need to [edit](../Systemd.md#editing-provided-units) the `ListenStream` (see [systemd.socket(5) § options](https://man.archlinux.org/man/systemd.socket.5#options)) of all the socket files to be consistent with `gpgconf --list-dirs`. The socket names use the hash of the non-default GnuPG home directory [\[7\]](https://github.com/gpg/gnupg/blob/260bbb4ab27eab0a8d4fb68592b0d1c20d80179c/common/homedir.c#L710-L713), so you can hardcode it without worrying about it changing.

## Configuration

gpg-agent can be configured via `~/.gnupg/gpg-agent.conf` file. The configuration options are listed in [gpg-agent(1)](https://man.archlinux.org/man/gpg-agent.1). For example you can change cache ttl for unused keys:

`~/.gnupg/gpg-agent.conf`
```
default-cache-ttl 3600
```

> **Tip:** To cache your passphrase for the whole session, please run the following command:
> ```
> $ /usr/lib/gnupg/gpg-preset-passphrase --preset XXXXX
> ```
>
> where XXXXX is the keygrip. You can get its value when running `gpg --with-keygrip --list-secret-keys`. The passphrase will be stored until `gpg-agent` is restarted. If you set up `default-cache-ttl` value, it will take precedence.
>
> It is necessary to allow this passphrase presetting by starting gpg-agent with the `--allow-preset-passphrase` or setting `allow-preset-passphrase` in `~/.gnupg/gpg-agent.conf`.

## Reload the agent

After changing the configuration, reload the agent using *gpg-connect-agent*:

```
$ gpg-connect-agent reloadagent /bye
```

The command should print `OK`.

However in some cases only the restart may not be sufficient, like when `keep-screen` has been added to the agent configuration. In this case you firstly need to kill the ongoing gpg-agent process and then you can restart it as was explained above.

## pinentry

`gpg-agent` can be configured via the `pinentry-program` stanza to use a particular [pinentry](https://archlinux.org/packages/?name=pinentry) user interface when prompting the user for a passphrase. For example:

`~/.gnupg/gpg-agent.conf`
```
pinentry-program /usr/bin/pinentry-curses
```

There are other pinentry programs that you can choose from - see `pacman -Ql pinentry | grep /usr/bin/`. You may need to install the relevant [optional dependencies](https://wiki.archlinux.org/title/Pacman#Installing_packages) for your chosen pinentry program.

> **Tip:**
> - The pinentry programs `/usr/bin/pinentry-gnome3` (GNOME), `/usr/bin/pinentry-qt`, `/usr/bin/pinentry-qt5` and `/usr/bin/pinentry-gtk` (generic) [\[8\]](https://web.archive.org/web/20250114083653/https://avaldes.co/2020/01/28/secret-service-keepassxc.html) support the [DBus Secret Service API](https://specifications.freedesktop.org/secret-service-spec/latest/), which allows for remembering passwords via a compliant manager such as [GNOME Keyring](../GNOME/Keyring.md), [KeePassXC](../KeePass.md#secret-service) or [KDE Wallet](../KDE_Wallet.md).
> - An alternative for [KDE Wallet](../KDE_Wallet.md) is `/usr/bin/pinentry-kwallet` which requires installing the [kwalletcli](https://aur.archlinux.org/packages/kwalletcli/) (AUR) package.

> **Note:** When using [KDE](../KDE.md), the Secret Service API integration is disabled to [prevent a deadlock](https://dev.gnupg.org/rPefb6de7fb2c15c1e31349b80fa7c8c1d4694c6cf) in case [KDE Wallet](../KDE_Wallet.md) uses GnuPG encryption. If you use KDE Wallet with the classic, blowfish encrypted file instead, re-enable the Secret Service API integration by setting the [environment variable](../Environment_variables.md) `PINENTRY_KDE_USE_WALLET` to a non-empty value. If you installed [KDE](../KDE.md) from the meta packages or package groups, you should already have [kwallet-pam](https://archlinux.org/packages/?name=kwallet-pam) installed, in which case your [KDE Wallet](../KDE_Wallet.md) was likely already created using blowfish encryption against your account password, so this [environment variable](../Environment_variables.md) should be safe to use.

Remember to [reload the agent](gpg-agent.md#reload-the-agent) after making changes to the configuration.

## Cache passwords

`max-cache-ttl` and `default-cache-ttl` defines how many seconds gpg-agent should cache the passwords. To enter a password once a session, set them to something very high, for instance:

`gpg-agent.conf`
```
max-cache-ttl 60480000
default-cache-ttl 60480000
```

For password caching in SSH emulation mode, set `default-cache-ttl-ssh` and `max-cache-ttl-ssh` instead, for example:

`gpg-agent.conf`
```
default-cache-ttl-ssh 60480000
max-cache-ttl-ssh 60480000
```

## Unattended passphrase

Starting with GnuPG 2.1.0 the use of gpg-agent and pinentry is required, which may break backwards compatibility for passphrases piped in from STDIN using the `--passphrase-fd 0` commandline option. In order to have the same type of functionality as the older releases two things must be done:

First, edit the gpg-agent configuration to allow *loopback* pinentry mode:

`~/.gnupg/gpg-agent.conf`
```
allow-loopback-pinentry
```

[Reload the agent](gpg-agent.md#reload-the-agent) if it is running to let the change take effect.

Second, either the application needs to be updated to include a commandline parameter to use loopback mode like so:

```
$ gpg --pinentry-mode loopback ...
```

...or if this is not possible, add the option to the configuration:

`~/.gnupg/gpg.conf`
```
pinentry-mode loopback
```

> **Note:** The upstream author indicates setting `pinentry-mode loopback` in `gpg.conf` may break other usage, using the commandline option should be preferred if at all possible. [\[9\]](https://dev.gnupg.org/T1772)

## SSH agent

*gpg-agent* has OpenSSH agent emulation. If you already use the GnuPG suite, you might consider using its agent to also cache your [SSH keys](../SSH_keys.md). Additionally, some users may prefer the PIN entry dialog GnuPG agent provides as part of its passphrase management.

### Set SSH_AUTH_SOCK

[Set](../Environment_variables.md#per-user) the following variables to communicate with *gpg-agent* instead of the default *ssh-agent*.

```
SSH_AGENT_PID=""
SSH_AUTH_SOCK="${XDG_RUNTIME_DIR}/gnupg/S.gpg-agent.ssh"
```

> **Note:**
> - If you are using a script to manage your variables, you may also unset `SSH_AGENT_PID` rather than setting it to `""`, via `unset SSH_AGENT_PID`.
> - If you set your `SSH_AUTH_SOCK` manually, keep in mind that your socket location may be different if you are using a custom `GNUPGHOME`. You can use the following bash example, or change `SSH_AUTH_SOCK` to the value of `gpgconf --list-dirs agent-ssh-socket`.
> - If GNOME Keyring is installed, it is necessary to [deactivate](../GNOME/Keyring.md#disabling) its ssh component. Otherwise, it will overwrite `SSH_AUTH_SOCK`.

Alternatively, depend on Bash. This works for non-standard socket locations as well:

`~/.bashrc`
```
unset SSH_AGENT_PID
if [ "${gnupg_SSH_AUTH_SOCK_by:-0}" -ne $$ ]; then
  export SSH_AUTH_SOCK="$(gpgconf --list-dirs agent-ssh-socket)"
fi
```

> **Note:** The test involving the `gnupg_SSH_AUTH_SOCK_by` variable is for the case where the agent is started as `gpg-agent --daemon /bin/sh`, in which case the shell inherits the `SSH_AUTH_SOCK` variable from the parent, *gpg-agent* [\[10\]](https://git.gnupg.org/cgi-bin/gitweb.cgi?p=gnupg.git;a=blob;f=agent/gpg-agent.c;hb=7bca3be65e510eda40572327b87922834ebe07eb#l1307).

### Configure pinentry to use the correct TTY

Also set the GPG_TTY and refresh the TTY in case user has switched into an X session as stated in [gpg-agent(1)](https://man.archlinux.org/man/gpg-agent.1). For example:

`~/.bashrc`
```
export GPG_TTY=$(tty)
gpg-connect-agent updatestartuptty /bye >/dev/null
```

If you use multiple terminals simultaneously and want *gpg-agent* to ask for passphrase via *pinentry-curses* from the same terminal where the *ssh* command was run, add the following to the SSH configuration file. This will make the TTY to be refreshed every time an *ssh* command is run [\[11\]](https://unix.stackexchange.com/a/499133):

`~/.ssh/config`
```
Match host * exec "gpg-connect-agent UPDATESTARTUPTTY /bye"
```

Note that GPG_TTY environment variable has to be set for this to work.

### Add SSH keys

Once *gpg-agent* is running you can use *ssh-add* to approve keys, following the same steps as for [ssh-agent](../SSH_keys.md#ssh-agent). The list of approved keys is stored in the `~/.gnupg/sshcontrol` file.

Once your key is approved, you will get a *pinentry* dialog every time your passphrase is needed. For password caching see [#Cache passwords](gpg-agent.md#cache-passwords).

### Using a PGP key for SSH authentication

You can also use your PGP key as an SSH key. This requires a key with the `Authentication` capability (see [#Custom capabilities](tips-and-tricks.md#custom-capabilities)). There are various benefits gained by using a PGP key for SSH authentication, including:

- Reduced key maintenance, as you will no longer need to maintain an SSH key.
- The ability to store the authentication key on a smartcard. GnuPG will automatically detect the key when the card is available, and add it to the agent (check with `ssh-add -l` or `ssh-add -L`). The comment for the key should be something like: `openpgp:key-id` or `cardno:card-id`.

To retrieve the public key part of your GPG/SSH key, run `gpg --export-ssh-key gpg-key`. If your key is authentication-capable but this command still fails with "Unusable public key", add a `!` suffix ([\[12\]](https://dev.gnupg.org/T2957)).

Unless you have your GPG key on a keycard, you need to add your key to `$GNUPGHOME/sshcontrol` to be recognized as a SSH key. If your key is on a keycard, its keygrip is added to `sshcontrol` implicitly. If not, get the keygrip of your key this way:

`$ gpg --list-keys --with-keygrip`
```
sub   rsa4096 2018-07-25 [A]
      Keygrip = 1531C8084D16DC4C36911F1585AF0ACE7AAFD7E7
```

Then edit `sshcontrol` like this. Adding the keygrip is a one-time action; you will not need to edit the file again, unless you are adding additional keys.

`$GNUPGHOME/sshcontrol`
```
1531C8084D16DC4C36911F1585AF0ACE7AAFD7E7
```

## Forwarding gpg-agent and ssh-agent to remote

> **This article or section needs expansion.** **Reason:** What about setting `ForwardAgent yes` as shown in [OpenSSH#Agent forwarding](../OpenSSH/tips-and-tricks.md#agent-forwarding)? (Discuss in [Talk:GnuPG](https://wiki.archlinux.org/title/Talk:GnuPG))

It is possible to forward one's gpg-agent to a remote machine by forwarding gpg sockets to the remote machine, as explained by the [GnuPG wiki](https://wiki.gnupg.org/AgentForwarding).

First, add the following line to `/etc/ssh/sshd_config` on the remote machine to enable automatic removal of stale sockets on connect. Without this, the socket(s) on the remote machine will need to removed manually before connecting with forwarding enabled for agent forwarding to work:

`/etc/ssh/sshd_config`
```
...
StreamLocalBindUnlink yes
...
```

> **Note:** You will have to [reload](../Help/Reading.md#control-of-systemd-units) `sshd.service` on the remote machine for the new configuration to be loaded by sshd.

On the client, use the `RemoteForward` SSH directive to forward traffic destined for a remote port, to a port on your local host. As described in [ssh_config(5) § RemoteForward](https://man.archlinux.org/man/ssh_config.5#RemoteForward), this directive's parameters are the listening socket path on the remote, and then the destination socket path on the local host. Your configuration should look something like this:

`~/.ssh/config`
```
Host remote_name
    ...
    RemoteForward remote_agent_socket local_agent_extra_socket
    RemoteForward remote_agent_ssh_socket local_agent_ssh_socket
```

The first line configures gpg-agent forwarding:

- *remote_agent_socket* is the output of `gpgconf --list-dir agent-socket` on the remote host.
- *local_agent_extra_socket* is `gpgconf --list-dir agent-extra-socket` on the local host.

The second line is optional. It configures ssh-agent forwarding:

- *remote_agent_ssh_socket* is `gpgconf --list-dir agent-ssh-socket` on the remote host.
- *local_agent_ssh_socket* is `gpgconf --list-dir agent-ssh-socket` on the local host.

> **Note:** If using ssh-agent forwarding, the remote should have `SSH_AUTH_SOCK` set to the output of `gpgconf --list-dir agent-ssh-socket` as mentioned in [#SSH agent](gpg-agent.md#ssh-agent)).

So, with the default paths, it would be:

```
    RemoteForward /run/user/1000/gnupg/S.gpg-agent /run/user/1000/gnupg/S.gpg-agent.extra
    RemoteForward /run/user/1000/gnupg/S.gpg-agent.ssh /run/user/1000/gnupg/S.gpg-agent.ssh
```

With this configuration in place, invoking `ssh remote_name` should automatically forward the gpg-agent to the remote, and allow the use of your gpg key(s) for both decryption/signing (and allows the use of ssh-agent with gpg if the second `RemoteForward` line is included).
