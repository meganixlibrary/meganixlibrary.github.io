---
title: "Bluetooth: Pairing"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bluetooth#Pairing"
license: "GFDL-1.3-or-later"
categories: ["Bluetooth"]
revision: 887931
updated: "2026-10-15"
part_of: "Bluetooth.md"
---

# Bluetooth: Pairing

> **Note:** Before using the Bluetooth device, make sure that it is not blocked by [rfkill](../Network_configuration/Wireless/tips-and-tricks.md#rfkill-caveat).

This section describes directly configuring *bluez* via the [bluetoothctl(1)](https://man.archlinux.org/man/bluetoothctl.1) command line tool, which might not be necessary if you are using an alternative front-end tool (such as GNOME Bluetooth).

The exact procedure depends on the devices involved and their input functionality. What follows is a general outline of pairing a device using *bluetoothctl*.

Start the `bluetoothctl` interactive command. Input `help` to get a list of available commands.

1. (optional) Select a default controller with `select MAC_address`.
2. (optional) Enter `power on` to turn the power to the controller on if the device is set to off. It is on by default; see [#Default adapter power state](configuration.md#default-adapter-power-state).
3. Enter `devices` to get the MAC address of the device with which to pair.
4. Enter device discovery mode with `scan on` command if device is not yet on the list.
5. Turn the agent on with `agent on` or choose a specific agent: if you press tab twice after `agent` you should see a list of available agents. A Bluetooth agent is what manages the Bluetooth 'pairing code'. It can either respond to a 'pairing code' coming in, or can send one out. The `default-agent` should be appropriate in most cases.[\[1\]](https://askubuntu.com/questions/763939/bluetoothctl-what-is-a-bluetooth-agent)
6. Enter `pair MAC_address` to do the pairing (tab completion works).
7. If using a device without a PIN, one may need to manually trust the device before it can reconnect successfully. Enter `trust MAC_address` to do so.
8. Enter `connect MAC_address` to establish a connection.

An example session may look this way:

`$ bluetoothctl`
```
[NEW] Controller 00:10:20:30:40:50 hostname [default]
[bluetooth]# agent KeyboardOnly
Agent registered

[bluetooth]# default-agent
Default agent request successful

[bluetooth]# power on
Changing power on succeeded
[CHG] Controller 00:10:20:30:40:50 Powered: yes

[bluetooth]# scan on
Discovery started
[CHG] Controller 00:10:20:30:40:50 Discovering: yes
[NEW] Device 00:12:34:56:78:90 device name
[CHG] Device 00:12:34:56:78:90 LegacyPairing: yes

[bluetooth]# pair 00:12:34:56:78:90
Attempting to pair with 00:12:34:56:78:90
[CHG] Device 00:12:34:56:78:90 Connected: yes
[CHG] Device 00:12:34:56:78:90 Connected: no
[CHG] Device 00:12:34:56:78:90 Connected: yes
Request PIN code
[agent] Enter PIN code: 1234
[CHG] Device 00:12:34:56:78:90 Paired: yes
Pairing successful
[CHG] Device 00:12:34:56:78:90 Connected: no

[bluetooth]# connect 00:12:34:56:78:90
Attempting to connect to 00:12:34:56:78:90
[CHG] Device 00:12:34:56:78:90 Connected: yes
Connection successful
```

## Dual boot pairing

For dual booting Linux systems, as shown in [#Saving the configuration](pairing.md#saving-the-configuration) simply ensure all files from `/var/lib/bluetooth/BT-Adapter-MAC-address` are identical on each installation, either by copying or symlinking them.

With Windows or macOS, to pair devices on dual boot setups you need to change the pairing keys on your Linux install to match.

This page only describes the manual method of doing so. To automate the process, see the [bt-dualboot project](https://github.com/x2es/bt-dualboot) (does not support [Bluetooth Low Energy](https://en.wikipedia.org/wiki/Bluetooth_Low_Energy)) and [the related repositories](https://github.com/x2es/bt-dualboot?tab=readme-ov-file#alternatives). For a semi-automated process, use the [bluetooth-dualboot script](https://github.com/nbanks/bluetooth-dualboot) which does not edit any files, but it helps you run the right commands and cut-and-paste the correct values.

### Setup

To do this, first pair your device on your Arch Linux install. Then reboot into the other OS and pair the device. Now you need to extract the pairing keys, but first switch off the Bluetooth devices to prevent any connection attempts.

> **Note:** Some devices, such as the [Logitech MX Master](../Logitech_MX_Master.md) and Logitech 604 Lightspeed, increment an octet of their MAC address (typically the last) every time that the device is paired with a new system. You should determine whether this is the case, so that it can be accounted for at the end of the process.

### For Windows

You can extract your Bluetooth keys on either Linux or Windows:

#### Extracting on Windows

First, boot into Windows.

The registry key containing the link keys may only be accessed by the [SYSTEM account](https://docs.microsoft.com/en-us/windows/security/identity-protection/access-control/local-accounts#system), which cannot be logged into. Therefore, you will need Microsoft's [PsExec](https://docs.microsoft.com/en-us/sysinternals/downloads/psexec) tool from the official Windows Sysinternals site in order to run `regedit.exe` as `SYSTEM`.

Download [PsTools](https://download.sysinternals.com/files/PSTools.zip), and extract `PsExec64.exe`.

In an administrator instance of a [command shell](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands#command-shell-overview), from the location of the extracted EXE, launch the registry editor:

```
> .\PsExec64.exe -s -i regedit.exe
```

In the registry editor, navigate to the following registry key:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\BTHPORT\Parameters\Keys
```

Within this registry key is one subkey per Bluetooth adapter, named by MAC address. If there are multiple subkeys, and you are unsure of which to use, follow [this guide](https://answers.microsoft.com/en-us/windows/forum/all/how-to-view-addresses-of-generic-bluetooth-input/36ead4de-e62f-43a0-b76d-b9708460ddfd) to find the MAC address for the desired Bluetooth adapter.

In the desired adapter's registry key, there is a name-value pair for each paired device, with the name being its MAC address. Additionally, you might see some subkeys named by MAC addresses, each containing name-value pairs with names like `LTK` or `IRK`. These subkeys (if any) are for Bluetooth 5.1 devices. If the device you're trying to share has a subkey, it is a Bluetooth 5.1 device. If it does not have a subkey, only a name-value pair, it is not a Bluetooth 5.1 device.

Right click on the adapter's registry key and export it as a *.reg* file. This is a text file that you can copy keys from. As mentioned, it contains pairing keys in name-value pairs for non-Bluetooth 5.1 devices, and pairing keys (and some other information) in per-device subkeys for Bluetooth 5.1 devices. Make this file available to your Linux installation and reboot into it.

If the device you want to share is *not* a Bluetooth 5.1 device, jump to [#Saving the configuration](pairing.md#saving-the-configuration). If it is a Bluetooth 5.1 device, you need to make some modifications to the pairing keys and the associated information before finishing up. Refer to [#Preparing Bluetooth 5.1 Keys](pairing.md#preparing-bluetooth-51-keys) to see how.

#### Extracting on Linux

> **Note:** If your Windows partition is encrypted with Bitlocker, you will not be able to access it from Linux using chntpw.

Boot into Arch. Install [chntpw](https://archlinux.org/packages/?name=chntpw). Mount your windows system drive. Change to the registry hive directory and start `chntpw` on the SYSTEM hive:

> **Tip:** If [rlwrap](https://archlinux.org/packages/?name=rlwrap) is installed, `chntpw` can be run as `rlwrap chntpw` to provide readline-style command-line editing and history.

```
$ cd /path/to/windows/system/Windows/System32/config
$ chntpw -e SYSTEM
```

Inside the `chntpw` environment, run:

```
> cd CurrentControlSet\Services\BTHPORT\Parameters\Keys
```

Instead of `CurrentControlSet`, you may see `ControlSet00X` (check using `ls`); use this instead:

```
> cd ControlSet00X\Services\BTHPORT\Parameters\Keys
```

There will probably be just one subkey, whose name is your Bluetooth adapter's MAC address. Show it with `ls` and `cd` into it:

```
> ls
> cd your-adapter's-mac-address
```

The subkey names under that adapter are the MAC addresses of the *devices* the adapter is paired to. Show them with `ls`, then `cd` into each of those you want to dual-pair:

```
> ls
> cd your-device's-mac-address
```

If this is *not* a Bluetooth 5.1 device, you will only see the pairing key:

`> ls`
```
Node has 0 subkeys and 1 values
size  type        value name    [value if type DWORD]
16    REG_BINARY <ab12cd34ef56>
```

If so, show a hexdump of your device's key using `hex`:

`> hex ab12cd34ef56`
```
:00000 XX XX XX XX XX XX XX XX XX XX XX XX XX XX XX XX (some other chars)
```

The "XX"s are the pairing key. Make note of which keys map to which MAC addresses.

If this *is* a Bluetooth 5.1 device, then you will see several keys corresponding to the one device:

```
Node has 0 subkeys and 8 values
  size     type              value name             [value if type DWORD]
    16  3 REG_BINARY         <LTK>
     4  4 REG_DWORD          <KeyLength>               16 [0x10]
     8  b REG_QWORD          <ERand>
     4  4 REG_DWORD          <EDIV>                 37520 [0x9290]
    16  3 REG_BINARY         <IRK>
     8  b REG_QWORD          <Address>
     4  4 REG_DWORD          <AddressType>              1 [0x1]
     4  4 REG_DWORD          <AuthReq>                 45 [0x2d]
```

Refer to [#Preparing Bluetooth 5.1 Keys](pairing.md#preparing-bluetooth-51-keys) to see how to use these, using `hex value_name` to obtain the requested values.

Finally, to import the key(s) into your Linux installation, proceed to [#Saving the configuration](pairing.md#saving-the-configuration).

### For macOS

Boot into macOS:

- For macOS Monterey or newer:
  1. Open Keychain Access (renamed to Passwords on macOS Tahoe and newer) and search for Bluetooth.
  2. Sort by date.
  3. If you've recently removed and reconnected the device then you can simply sort the keys by date modified and pick the latest. It is probably called MobileBluetooth (for older Bluetooth devices) or is just an UUID (for Bluetooth 5.1+).
  4. Double click on the entry. Check that the MAC address in the Account field matches the MAC address of your device.
  5. Click the "Show password" checkbox. You will now need to enter your password, twice.
  6. Copy the text in the password field, it's actually an XML file (`⌘+a` `⌘+c`)
  7. Paste the text in `bt_keys.txt` in your home directory.
- For High Sierra or newer, run the following in a terminal:
  ```
  # defaults read /private/var/root/Library/Preferences/com.apple.bluetoothd.plist LinkKeys > ~/bt_keys.txt
  ```
- For Sierra or older, run the following in a terminal:
  ```
  # defaults read /private/var/root/Library/Preferences/blued.plist LinkKeys > ~/bt_keys.txt
  ```

The `~/bt_keys.txt` file now contains the established Bluetooth keys. For older versions of macOS (High Sierra and older) you will have to reverse the keys before proceeding. For example, `98 54 2f aa bb cc dd ee ff gg hh ii jj kk ll mm` becomes `MM LL KK JJ GG FF EE DD CC BB AA 2F 54 98`.

> **Note:** The reversal can be done with the following [Python](../Python.md) code:
> ```
> >>> key = "98 54 2f aa bb cc dd ee ff gg hh ii jj kk ll mm"
> >>> " ".join(reversed(key.split()))
> ```

If this is a Bluetooth 5.1 device, then there will be more than one key corresponding to one device. Refer to [#Preparing Bluetooth 5.1 Keys](pairing.md#preparing-bluetooth-51-keys) to see how to use these.

Finally, to import the key(s) into your Linux installation, reboot into Linux and proceed to [#Saving the configuration](pairing.md#saving-the-configuration).

### Preparing Bluetooth 5.1 Keys

> **This article or section needs expansion.** **Reason:** We are still working on getting a comprehensive idea of how these work across vendors. For now, documenting specific devices' compatibility with these methods is helpful - especially non-Logitech data points. (Discuss in [Talk:Bluetooth#Bluetooth 5.1 Devices](https://wiki.archlinux.org/title/Talk:Bluetooth#Bluetooth_5.1_Devices))

If you observed the presence of Bluetooth 5.1 keys while following [#For Windows](pairing.md#for-windows) or [#For macOS](pairing.md#for-macos), you must apply certain transformations to their values before importing them into Linux. Create the requested files with their appropriate contents, for installation in [#Saving the configuration](pairing.md#saving-the-configuration). This process will depend on the device, and some of the values have to be manipulated; code utilities for doing so are provided below.

| Device | Source Key and Transformations (Windows) | Source Key and Transformations (macOS) | Destination Key File |
|---|---|---|---|
| - Logitech MX Anywhere 3S<br>- Logitech MX Master 3<br>- Logitech MX Master 3S<br>- Logitech MX Keys<br>- Logitech MX Keys Mini<br>- Logitech MX Mechanical<br>- Xbox One S Wireless Controller | - Copy `IRK`.<br>- Remove the spaces between the hex octets. | ? | `IdentityResolvingKey.Key` |
| - Logitech MX Anywhere 3S<br>- Logitech MX Master 3<br>- Logitech MX Master 3S<br>- Logitech MX Keys<br>- Logitech MX Keys Mini<br>- Logitech MX Mechanical<br>- Xbox One S Wireless Controller | - Copy `LTK`.<br>- Remove the spaces between the hex octets. | ? | `SlaveLongTermKey.Key` and `PeripheralLongTermKey.Key` |
| - Logitech MX Anywhere 3S<br>- Logitech MX Master 3<br>- Logitech MX Master 3S<br>- Logitech MX Keys<br>- Logitech MX Keys Mini<br>- Logitech MX Mechanical<br>- Xbox One S Wireless Controller | `ERand` and `EDIV` should be `0` | *Random Number* and *Encrypted Diversifier* should be `0`. | – |
| - Logitech MX Anywhere 2S<br>- ELECOM Bitra | - Copy `IRK`.<br>- Remove the spaces between the hex octets. | ? | `IdentityResolvingKey.Key` |
| - Logitech MX Anywhere 2S<br>- ELECOM Bitra | - Copy `CSRK`.<br>- Remove the spaces between the hex octets. | ? | `LocalSignatureKey.Key` |
| - Logitech MX Anywhere 2S<br>- ELECOM Bitra | - Copy `LTK`.<br>- Remove the spaces between the hex octets. | ? | `LongTermKey.Key` |
| - Logitech MX Anywhere 2S<br>- ELECOM Bitra | - Copy `KeyLength`.<br>- Convert the whole number to decimal. | ? | `LongTermKey.EncSize` |
| - Logitech MX Anywhere 2S<br>- ELECOM Bitra | - Copy `EDIV`.<br>- Convert the whole number to decimal. | ? | `LongTermKey.EDiv` |
| - Logitech MX Anywhere 2S<br>- ELECOM Bitra | - Copy `ERand`.<br>- Reverse the order of the octets.<br>- Convert the whole number to decimal. | ? | `LongTermKey.Rand` |
| - Dygma Defy | - Copy `IRK`.<br>- Remove the spaces (or commas) between the hex octets. | ? | `IdentityResolvingKey.Key` |
| - Dygma Defy | - Copy `LTK`.<br>- Remove the spaces (or commas) between the hex octets. | ? | `LongTermKey.Key` |
| - Dygma Defy | - Copy `KeyLength`.<br>- Convert the whole number from hex to decimal. | ? | `LongTermKey.EncSize` |
| - Dygma Defy | - Copy `EDIV`.<br>- Convert the whole number from hex to decimal. | ? | `LongTermKey.EDiv` |
| - Dygma Defy | - Copy `ERand`.<br>- Reverse the order of the octets and remove the spaces (or commas).<br>- Convert the whole number from hex to decimal. | ? | `LongTermKey.Rand` |
| - Royal Kludge F68 keyboard is like the Logitech MX Anywhere 2S | - Also copy `CSRKInbound` too.<br>- Remove the spaces between the hex octets. | ? | `RemoteSignatureKey.Key` |
| - ThinkPad TrackPoint Keyboard II<br>- Pebble M350 mouse<br>- Logitech G604 Lightspeed mouse | - Copy `IRK`.<br>- Reverse the order of the octets. | - Copy *Remote IRK*.<br>- Convert from base64 to hex. | `IdentityResolvingKey.Key` |
| - ThinkPad TrackPoint Keyboard II<br>- Pebble M350 mouse<br>- Logitech G604 Lightspeed mouse | - Copy `LTK`.<br>- Remove the spaces between the hexadecimal octets. | - Copy *Remote Encryption* > *Long-term Key*.<br>- Convert from base64 to hex. | `LongTermKey.Key` |
| - ThinkPad TrackPoint Keyboard II<br>- Pebble M350 mouse<br>- Logitech G604 Lightspeed mouse | - Copy `ERand`.<br>- Reverse the order of the octets.<br>- Convert the whole number to decimal. | - Copy *Remote Encryption* > *Random Number*.<br>- Convert from base64 to a little-endian decimal number (see Python code below). | `LongTermKey.Rand` |
| - ThinkPad TrackPoint Keyboard II<br>- Pebble M350 mouse<br>- Logitech G604 Lightspeed mouse | - Copy `EDIV`.<br>- Reverse the order of the octets.<br>- Convert the whole number to decimal. | - Copy *Remote Encryption* > *Encrypted Diversifier*.<br>- Convert from base64 to a little-endian decimal number (see Python code below). | `LongTermKey.EDiv` |
| Other devices | - Copy `LTK`.<br>- Remove the spaces between the hex octets. | - Copy *Remote IRK*.<br>- Convert from base64 to hex. | `LongTermKey.Key` |
| Other devices | - Copy `ERand`.<br>- Reverse the order of the octets.<br>- Convert the whole number to decimal. | - Copy *Remote Encryption* > *Long-term Key*.<br>- Convert from base64 to hex. | `LongTermKey.Rand` |
| Other devices | - Copy `EDIV`.<br>- Remove the spaces between the hex octets. | - Copy *Remote Encryption* > *Encrypted Diversifier*.<br>- Convert from base64 to hex.<br>- Reverse the order of the octets. | `LongTermKey.EDiv` |
| Xbox wireless controller | - Copy `LTK`.<br>- Remove the spaces between the hex octets. | ? | `SlaveLongTermKey.Key` |

> **Note:**
> - To just remove the spaces from a value, you can use [this online tool](https://www.browserling.com/tools/remove-all-whitespace) or this [Python](../Python.md) code:
> ```
> >>> "key_value".replace(" ", "")
> ```
> - This Python code does only the octet reversal:
> ```
> >>> ERand=" 63 02 84 B8 5D 40 44 DF   "
> >>> ERand=list(reversed(ERand.strip().split()))
> ```
> - This Python code does the additional decimal conversion required for some:
> ```
> >>> int("".join(ERand), 16)
> 16088054540146049635
> ```
> - This Python code does the base64 to hex conversion:
> ```
> binascii.hexlify(base64.decodebytes(b'...')).upper()
> ```
> - This Python code does the full macOS Encrypted Diversifier conversion:
> ```
> struct.unpack('<H', base64.decodebytes(b'...'))
> ```
> - This Python code does the full macOS Random Number conversion:
> ```
> struct.unpack('<Q', base64.decodebytes(b'...'))
> ```

For an example of the general case:

- An `LTK` of `48 4D AF CD 0F 92 22 88 0A 52 9A F4 76 DA 8B 94` makes for a `LongTermKey.Key` of `484DAFCD0F9222880A529AF476DA8B94`.
- An `ERand` of `63 02 84 B8 5D 40 44 DF` makes for a `Rand` of `16088054540146049635`.
- An `EDIV` of `37520` makes for an `EDiv` of `37520`.

### Saving the configuration

Now that you have the keys change user to root, then continue with:

```
# cd /var/lib/bluetooth/BT-Adapter-MAC-address
```

Here you will find folders for each paired Bluetooth device. For each device you want to pair with Arch and your dual boot, do the following:

```
# cd device-MAC-address
```

> **Note:** At this point, if you are using a device which increments its MAC address on pairing, you must move the MAC address directory to the incremented path. Either copy the MAC address from Windows, or increment it yourself while minding the fact that each octet is a two-digit [hexadecimal](https://en.wikipedia.org/wiki/Hexadecimal) number.

If you have a pairing key (i.e. this is not a Bluetooth 5.1 device), then edit the `info` file and change the key under `[LinkKey]`. E.g.:

`info`
```
[LinkKey]
Key=XXXXXXXXXXXXXXX
```

> **Note:** You will have to make sure that all the letters are in capital case. Remove any spaces.

If you have several keys, as in Bluetooth 5.1, edit the `info` file and substitute all applicable keys with their recorded values. E.g. for an Xbox One S Wireless Controller:

`info`
```
[IdentityResolvingKey]
Key=<IdentityResolvingKey.Key>

[PeripheralLongTermKey]
Key=<PeripheralLongTermKey.Key>

[SlaveLongTermKey]
Key=<SlaveLongTermKey.Key>
```

Then [restart](../Help/Reading.md#control-of-systemd-units) `bluetooth.service` and `pulseaudio` (with `pulseaudio -k && pulseaudio --start`).

You should be able to connect to your device now.

> **Note:** Depending on your Bluetooth manager, you may need to perform a full reboot in order to reconnect to the device.
