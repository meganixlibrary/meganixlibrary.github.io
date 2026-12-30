---
title: "PulseAudio/Examples: Allowing multiple users to share a PulseAudio daemon"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Allowing_multiple_users_to_share_a_PulseAudio_daemon"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Allowing multiple users to share a PulseAudio daemon

Normally each system user runs their own instance of PulseAudio and the instance is only accessible by the user running it. This is a security measure which prevents other users from accessing potentially sensitive audio channels such as voice calls. However, there are situations in which it is desirable to isolate an application by running it as a separate user. For example, one may wish to run a web browser as a different user while still being able to listen to audio from the browser while using the primary user account. Another use is to share a Bluetooth headset among multiple system users.

This can be achieved by creating a UNIX socket to allow other users to access the primary user's PulseAudio daemon. With this setup, the primary user account runs the PulseAudio daemon and the other user accounts connect to it and share it. Note that the following assumes that the environment variable `XDG_CONFIG_HOME` points to the default location `~/.config`. If this is not the case, replace `~/.config` with the correct path in the examples below.

## Primary user setup

The primary user should add the following directive to create a UNIX socket and accept connections from other users:

`~/.config/pulse/default.pa`
```
load-module module-native-protocol-unix auth-anonymous=1 socket=/tmp/pulse-socket
```

Note that this will allow **all** users on the system to access the primary user's PulseAudio server and thus all audio data. A more secure solution is to create a custom [user group](../../Users_and_groups.md#group-management) for shared audio and limit the socket to it. For example, to allow only users in the group `sharepulse` to access the socket, change the line to

`~/.config/pulse/default.pa`
```
load-module module-native-protocol-unix auth-group=sharepulse socket=/tmp/pulse-socket
```

Since the PulseAudio server reads `/etc/group` directly, this will not work if the secondary user is [chrooted](pulseaudio-from-within-a-chroot.md); in this case, use cookie files for authentication as described below.

After adding the line, start the PulseAudio daemon on the primary user's account.

## Secondary user setup

The secondary user should add the following line to `/home/secondary-user/.config/pulse/client.conf`:

`~/.config/pulse/client.conf`
```
default-server = unix:/tmp/pulse-socket
```

where `/tmp/pulse-socket` is the path to the UNIX socket set in the primary user's `default.pa` file above. If the primary user has restricted the socket to a specific system group, the secondary user must be added to it.

If the socket is not restricted to a specific system group and `auth-anonymous=1` is not used, the secondary user will also need to copy the primary user's PulseAudio daemon cookie (`/home/primary-user/.config/pulse/cookie`) to `/home/secondary-user/.config/pulse/cookie` in their configuration directory. Alternatively, the primary user can copy the cookie to a location accessible by the intended system users (e.g. `/tmp/sharepulse/pa_cookie`) and the secondary user can access it by adding the following line to the client configuration file:

`~/.config/pulse/client.conf`
```
cookie-file = /tmp/sharepulse/pa_cookie
```

The secondary user should now have full access to the primary user's PulseAudio daemon and all audio should be accessible to bother users. To grant access to more users, simply repeat the setup for the secondary user on each user account.

## Alternative setup

If there is no primary user to reliably run the shared PulseAudio daemon, the following script can be used by all users in a group (`sharepulse` in this example) to check if a shared server is already running and launch one if not (requires [inotify-tools](https://archlinux.org/packages/?name=inotify-tools)).

`pulseaudio-shared`
```
#!/usr/bin/bash
set -eu

# The group with access to the shared PulseAudio daemon.
PA_GROUP=sharepulse

# The shared directory.
PA_DIR=/tmp/sharepulse

# Restrict access to users outside of the group.
umask 007

# Create a group-restricted common directory for the socket and cookie if missing.
if [[ ! -e $PA_DIR ]]
then
  /usr/bin/mkdir -p -- "$PA_DIR"
  /usr/bin/chgrp -- "$PA_GROUP" "$PA_DIR"
  /usr/bin/chmod -- g+s "$PA_DIR"
fi

function start_daemon()
{

  # Only start the daemon if one is not already running.
  if [[ ! -e $PA_DIR/socket ]]
  then
    echo "Attempting to (re)start the PulseAudio daemon."

    # Create a new random common cookie.
    /usr/bin/dd if=/dev/urandom of="$PA_DIR/cookie" bs=256 count=1

    # Copy it to the configuration directory of the user running the daemon.
    /usr/bin/cp -- "$PA_DIR/cookie" "${XDG_CONFIG_HOME:-$HOME/.config}/pulse/cookie"

    # Start the daemon.
    /usr/bin/pulseaudio "$@" || true

    # Kill the daemon if it is not the owner of the socket.
    if [[ ! -O $PA_DIR/socket ]]
    then
      /usr/bin/pulseaudio --check && /usr/bin/pulseaudio -k
    fi
  fi
}

# Restart the daemon when necessary.
while true
do
  # Wait for the socket to be deleted when a running daemon is killed. If the
  # socket does not exist then this will be skipped.
  inotifywait -e delete_self "$PA_DIR/socket" || true
  start_daemon
done
```

Each user will need to add the following lines to their PulseAudio configuration files to configure the daemon and clients to use the shared socket and cookie:

`~/.config/pulse/default.pa`
```
load-module module-native-protocol-unix auth-group=sharepulse socket=/tmp/sharepulse/socket
```

`~/.config/pulse/client.conf`
```
default-server = unix:/tmp/sharepulse/socket
cookie-file = /tmp/sharepulse/cookie
```

*pulseaudio-shared* should be run by each user when logging in (e.g. via their Bash profile or their desktop environment's autostart file) to start the daemon when needed. Any arguments passed to the script will be passed through to the PulseAudio daemon. When any shared daemon is stopped, *pulseaudio-shared* will automatically restart as the current user and all other users should reconnect to the new daemon automatically.

## Troubleshooting

### No sound when switching TTY

If the sound stops when switching between users on different TTYs or desktop environments (`Ctrl+Alt+Fn`) then the users likely do not have access to the sound hardware when their TTY session is not selected. This can be fixed by adding the users to the `audio` group; see [Users and groups#Pre-systemd groups](../../Users_and_groups.md#pre-systemd-groups).
