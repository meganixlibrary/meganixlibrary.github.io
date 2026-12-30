---
title: "Arduino"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Arduino"
license: "GFDL-1.3-or-later"
categories: ["Development", "Science"]
revision: 887897
updated: "2026-10-14"
---

# Arduino

> **This article or section is out of date.** **Reason:** Multiple sections refer to IDE version 1 or 2, but neither is in the official repositories. (Discuss in [Talk:Arduino](https://wiki.archlinux.org/title/Talk:Arduino))

**Related articles**

- [AVR](AVR.md)
- [ESP32](ESP32.md)

[Arduino](https://en.wikipedia.org/wiki/Arduino) is an open-source electronics prototyping platform based on flexible, easy-to-use hardware and software. It is intended for artists, designers, hobbyists, and anyone interested in creating interactive objects or environments.

Once hooked up and configured, the user may perform read/write tasks over the established serial connection. Examples are interfacing over UART using a [serial monitoring program](Working_with_the_serial_console.md#making-connections) or programming the microcontroller. Writing, compiling and uploading your code is facilitated by using the official Arduino IDE, which is available in the official repositories. Equally, the user may use a compiler and programmer of choice to program the microcontroller.

## Installation

- [Install](Help/Reading.md#installation-of-packages) [arduino-cli](https://archlinux.org/packages/?name=arduino-cli) for the official CLI.
- [Install](Help/Reading.md#installation-of-packages) [arduino-ide-bin](https://aur.archlinux.org/packages/arduino-ide-bin/) (AUR) for the official GUI.
- Enable [user access](Arduino.md#accessing-serial) to the device.
- You may need to [load](Kernel_module.md) the `cdc-acm` module.

### Arduino IDE 1.x

The following section only applies to the 1.x version of the IDE. However, it may be possible to adapt some of this for the new IDE.

#### AVR Boards

To use AVR boards such as the Arduino Uno, you can install [arduino-avr-core](https://aur.archlinux.org/packages/arduino-avr-core/) (AUR) optionally to use Arch Linux upstream avr-gcc instead of the bundled older avr-core. If you still want to use the older arduino-core you need to [install it in the board manager](https://docs.arduino.cc/learn/starting-guide/cores). You can always switch between the different cores in the *Tools > Board* menu.

#### Pinoccio Scout

[Pinoccio Scouts](https://web.archive.org/web/20150201114941/https://pinocc.io/) can also be programmed using the Arduino IDE. Instructions can be found [here](https://web.archive.org/web/20160611045134/https://pinocc.io/solo). Alternatively, you can install [arduino-pinoccio](https://aur.archlinux.org/packages/arduino-pinoccio/) (AUR).

#### Intel Galileo

To use the Intel Galileo boards with Arch Linux, install the Arduino IDE and download the Galileo tools package via *Tools > Board > Boards Manager*. To fix the installation, you can follow [this GitHub post](https://github.com/arduino/Arduino/issues/5523).

### Arduino IDE 1.x or 2.x

These steps should be valid for both versions of the IDE.

#### AVR Boards

AVR boards are automatically installed by the 2.x release of the IDE; however, on both the 1.x and 2.x releases, the AVR boards can be managed from the boards manager.

#### SparkFun

To use SparkFun boards such as the Pro Micro, you need to download their board definitions. More information [here](https://learn.sparkfun.com/tutorials/pro-micro--fio-v3-hookup-guide/installing-mac--linux) and [here](https://github.com/sparkfun/Arduino_Boards).

#### RedBear Duo

You might need to install [perl-archive-zip](https://archlinux.org/packages/?name=perl-archive-zip) or you will get an error about missing crc32.

## Configuration

Most Arduino boards have a USB port which can be used for establishing a serial connection. This serial connection allows the user to program the board. The main microcontroller of most Arduinos, however, does not have a USB interface built-in. Hence, the board is usually equipped with a USB-to-serial chip in between the main microcontroller and the USB port.

To achieve the serial connection over USB, most genuine Arduino boards are equipped with another ATmega microcontroller (e.g., ATmega16U2) or an FTDI USB UART converter (e.g., FT232RL). Both of these chips register themselves over USB as an ACM device, and as such, Linux will use the `cdc_acm` [module](Kernel_module.md). The Arduino will then show up as `/dev/ttyACMx`.

Non-genuine Arduino boards cheap out on the interfacing chip. They are typically equipped with a Chinese WCH CH340x or a counterfeit of the aforementioned models. The CH340x exposes itself as a proprietary UART over USB device. Here the `ch341` [module](Kernel_module.md) is used, making such Arduinos show up as `/dev/ttyUSBx`. This naming pattern may be customized by [altering udev rules](Arduino.md#consistent-naming-of-arduino-devices).

Some boards may be equipped with a main microcontroller which does expose a native USB interface by itself. Whether the board has a dedicated interface chip or not, genuine boards will come out of the factory with a proper [boot loader](https://docs.arduino.cc/built-in-examples/arduino-isp/ArduinoISP/) preinstalled. Such boot loaders automatically establish a serial connection over USB once they are connected.

> **Note:** Some boards, notably the Pro Mini, do not expose USB at all and must be programmed with additional hardware.

> **Tip:** It may be useful to monitor the kernel messages with `dmesg` as the board is being plugged in. If a successful connection has been established, the assigned port can be read therein.

### Accessing serial

For the boards that expose a UART over USB, it is necessary to allow read/write access to the serial port to users [\[1\]](https://arduino.stackexchange.com/a/21219). As explained in [Udev#Allowing regular users to use devices](Udev.md#allowing-regular-users-to-use-devices), create a file containing:

`/etc/udev/rules.d/01-ttyusb.rules`
```
ACTION!="remove", SUBSYSTEMS=="usb-serial", TAG+="uaccess"
ACTION!="remove", SUBSYSTEMS=="tty", TAG+="uaccess"
```

Make sure the number prefix for the filename is below `73-seat-late.rules` for it to process and provide the `TAG=uaccess` rights for the device.

[Reload the udev rules](Udev.md#loading-new-rules) and replug the Arduino device. Before uploading to the Arduino, be sure to set the correct serial port, board, and processor from the Tools menu in 1.x and the Select board option (located at the top of the IDE) in 2.x.

> **Note:** Remember to keep any serial monitoring programs closed during uploading code in order to free the serial port for the programmer.

## Communicating with the device

### Using the CLI

More documentation about the [arduino-cli](https://archlinux.org/packages/?name=arduino-cli) can be found at the [official arduino-cli website](https://arduino.github.io/arduino-cli/1.4/getting-started/).

Start with listing the boards connected to your computer:

```
$ arduino-cli board list

# example output
Port         Protocol Type              Board Name              FQBN                 Core
/dev/ttyUSB0 serial   Serial Port (USB) Arduino/Genuino MKR1000 arduino:samd:mkr1000 arduino:samd
/dev/ttyUSB1 serial   Serial Port (USB) Unknown
```

Then, after creating a sketch, compile it with:

```
$ arduino-cli compile --fqbn <fully_qualified_board_name> MySketch
```

Finally, upload the compiled sketch with:

```
$ arduino-cli upload -p <port> --fqbn <fully_qualified_board_name> MySketch
```

If the upload command fails with insufficient permissions, make sure that regular users have read/write access to USB ports. If it fails with DEVICE_BUSY, make sure that no other program like [arduino-ide-bin](https://aur.archlinux.org/packages/arduino-ide-bin/) (AUR) is currently using the device.

### stty

Preparing:

```
# stty -F /dev/ttyACM0 cs8 9600 ignbrk -brkint -imaxbel -opost -onlcr -isig -icanon -iexten -echo -echoe -echok -echoctl -echoke noflsh -ixon -crtscts
```

Sending commands through Terminal without a new line after the command

```
# echo -n "Hello World" > /dev/ttyACM0
```

> **Note:** As autoreset on serial connection is activated by default on most boards, you need to disable this feature if you want to communicate directly with your board with the last command instead of a terminal emulator (Arduino IDE, screen, Picocom...). If you have a Leonardo board, you are not concerned by this, because it does not autoreset. If you have an Uno board, connect a 10 µF capacitor between the RESET and GND pins. If you have another board, connect a 120-ohm resistor between the RESET and 5V pins. See <https://playground.arduino.cc/Main/DisablingAutoResetOnSerialConnection> for more details.

Reading what your Arduino has to tell you:

```
$ cat /dev/ttyACM0
```

### Arduino-Builder

> **This article or section is out of date.** **Reason:** This section was written before the release of the 2.x version of the IDE, and the description of the functions might be inaccurate. On the GitHub page for the Arduino-Builder, it has been stated that the Arduino-Builder is being phased out in favor of the Arduino CLI (Discuss in [Talk:Arduino](https://wiki.archlinux.org/title/Talk:Arduino))

You can also build Arduino sketches with the [arduino-builder](https://aur.archlinux.org/packages/arduino-builder/) (AUR) command line tool. In order to use the provided [arduino-avr-core](https://aur.archlinux.org/packages/arduino-avr-core/) (AUR) with upstream [avr-gcc](https://archlinux.org/packages/?name=avr-gcc) and [avrdude](https://archlinux.org/packages/?name=avrdude) you need to create a small settings file:

`build.options.json`
```
{
    "fqbn": "archlinux-arduino:avr:uno",
    "hardwareFolders": "/usr/share/arduino/hardware",
    "toolsFolders": "/usr/bin"
}
```

Compile a sketch with:

```
$ arduino-builder -build-options-file build.options.json blink.ino
```

Or pass all options via command line:

```
$ arduino-builder -fqbn archlinux-arduino:avr:uno -hardware /usr/share/arduino/hardware -tools /usr/bin blink.ino
```

## Alternatives to the IDE

### Arduino-CMake

Using [Arduino-CMake-Toolchain](https://github.com/a9183756-gh/Arduino-CMake-Toolchain) and [CMake](https://www.cmake.org/cmake/resources/software.html) you can build Arduino firmware from the command line using multiple build systems. CMake lets you generate the build system that fits your needs, using the tools you like. It can generate any type of build system, from simple Makefiles, to complete projects for Eclipse, Visual Studio, XCode, etc.

Requirements: [cmake](https://archlinux.org/packages/?name=cmake), [arduino](https://archlinux.org/groups/x86_64/arduino/), [avr-gcc](https://archlinux.org/packages/?name=avr-gcc), [avr-binutils](https://archlinux.org/packages/?name=avr-binutils), [avr-libc](https://archlinux.org/packages/?name=avr-libc), [avrdude](https://archlinux.org/packages/?name=avrdude).

### Makefile

Instead of using the Arduino IDE, it is possible to use another editor and a Makefile.

Set up a directory to program your Arduino and copy the Makefile into this directory. A copy of the Makefile can be obtained from [this GitHub template](https://github.com/tomswartz07/arduino-makefile). You will have to modify this a little bit to reflect your settings. The makefile should be pretty self-explanatory. Here are some lines you may have to edit.

```
PORT = usually /dev/ttyUSBx, where x is the usb serial port your arduino is plugged into
TARGET = your sketch's name
ARDUINO = /usr/share/arduino/lib/targets/arduino
```

Depending on which library functions you call in your sketch, you may need to compile parts of the library. To do that, you need to edit your SRC and CXXSRC to include the required libraries.

Now you should be able to `make && make upload` to your board to execute your sketch.

### Arduino-mk

[arduino-mk](https://github.com/sudar/Arduino-Makefile) is another alternative Makefile approach. It allows users to have a local Makefile that includes Arduino.mk.

For Arduino 1.5, try the following local Makefile (because Arduino 1.5's library directory structure is slightly different):

```
ARDUINO_DIR = /usr/share/arduino
ARDMK_DIR = /usr/share/arduino
AVR_TOOLS_DIR = /usr
AVRDUDE_CONF = /etc/avrdude.conf
ARDUINO_CORE_PATH = /usr/share/arduino/hardware/archlinux-arduino/avr/cores/arduino
ARDUINO_PLATFORM_LIB_PATH = /usr/share/arduino/hardware/archlinux-arduino/avr/libraries
BOARDS_TXT = /usr/share/arduino/hardware/archlinux-arduino/avr/boards.txt
ARDUINO_VAR_PATH = /usr/share/arduino/hardware/archlinux-arduino/avr/variants
BOOTLOADER_PARENT = /usr/share/arduino/hardware/archlinux-arduino/avr/bootloaders


BOARD_TAG    = uno
ARDUINO_LIBS =

include /usr/share/arduino/Arduino.mk
```

In some cases you could need to install [avr-libc](https://archlinux.org/packages/?name=avr-libc) and [avrdude](https://archlinux.org/packages/?name=avrdude).

### Scons

Using [scons](https://www.scons.org/) together with [arscons](https://github.com/suapapa/arscons) it is very easy to use to compile and upload Arduino projects from the command line. Scons is based on Python, and you will need python-pyserial to use the serial interface. Install [python-pyserial](https://archlinux.org/packages/?name=python-pyserial), [scons](https://archlinux.org/packages/?name=scons), and [arduino](https://archlinux.org/groups/x86_64/arduino/).

That will get the dependencies you need too. Create a project directory (e.g., test), then create an Arduino project file in your new directory. Use the same name as the directory and add .ino (e.g., test.ino). Get the [SConstruct](https://github.com/suapapa/arscons/blob/master/SConstruct) script from arscons and put it in your directory. Have a peek in it and, if necessary, edit it. It is a Python script. Edit your project as you please, then run

```
$ scons                # This will build the project
$ scons upload         # This will upload the project to your Arduino
```

### PlatformIO

[PlatformIO](https://docs.platformio.org/en/latest/core/quickstart.html) is a [Python](Python.md) tool to build and upload sketches for multiple hardware platforms. At the moment of writing, these are Arduino/AVR-based boards, TI MSP430 and TI TM4C12x boards. In the near future the author plans to add a library function that allows you to search and include libraries directly from GitHub.

#### Installation

Install the [platformio-core](https://archlinux.org/packages/?name=platformio-core) package.

#### Usage

The following is based on the official [PlatformIO quickstart guide](https://docs.platformio.org/en/latest/core/quickstart.html), which shows how to create and upload an example project.

Create a new directory for the PlatformIO project and enter the directory. Then run the following command to initialize the project for a specific board (here the megaatmega2560):

```
$ pio project init --board megaatmega2560
```

This downloads the tool chain and dependencies and creates `platformio.ini`:

`platformio.ini`
```
; PlatformIO Project Configuration File
[env:megaatmega2560]
platform = atmelavr
board = megaatmega2560
framework = arduino
```

Create and add code to main.cpp in the src/ folder, such as the example code in the [quickstart guide](https://docs.platformio.org/en/latest/core/quickstart.html).

Then compile the code and upload it to the devices specified in platformio.ini:

```
$ pio run
$ pio run --target upload
```

### Emacs

It is possible to configure [Emacs](Emacs.md) as an IDE.

Install the package [emacs-arduino-mode-git](https://aur.archlinux.org/packages/emacs-arduino-mode-git/) (AUR) in order to enable the `arduino-mode` in Emacs.

Add to the init script:

`~/.emacs`
```
;; arduino-mode
(require 'cl)
(autoload 'arduino-mode "arduino-mode" "Arduino editing mode." t)
(add-to-list 'auto-mode-alist '("\.ino$" . arduino-mode))
```

You can compile and upload the sketches using `Arduino-mk` (see above) with `M-x compile` `make upload`.

Main resource: [here](https://www.emacswiki.org/emacs/ArduinoSupport).

## Troubleshooting

### Consistent naming of Arduino devices

If you have more than one Arduino, you may have noticed that their names `/dev/ttyUSB[0-9]` are assigned in the order of connection. In the IDE this is not so much of a problem, but when you have programmed your own software to communicate with an Arduino project in the background this can be annoying. Use the following *udev* rules to assign static symlinks to your Arduino's:

`/etc/udev/rules.d/52-arduino.rules`
```
SUBSYSTEMS=="usb", KERNEL=="ttyUSB[0-9]*", ATTRS{idVendor}=="0403", ATTRS{idProduct}=="6001", SYMLINK+="sensors/ftdi_%s{serial}"
```

Your Arduino's will be available under names like `/dev/sensors/ftdi_A700dzaF`. If you want, you can also assign more meaningful names to several devices like this:

`/etc/udev/rules.d/52-arduino.rules`
```
SUBSYSTEMS=="usb", KERNEL=="ttyUSB[0-9]*", ATTRS{idVendor}=="0403", ATTRS{idProduct}=="6001", ATTRS{serial}=="A700dzaF", SYMLINK+="arduino/nano"
```

which will create a symlink in `/dev/arduino/nano` to the device with the specified serial number. You do need to unplug and replug your Arduino for this to take effect or run:

```
# udevadm trigger
```

Common `idVendor`/`idProduct` pairs can be found in `/usr/share/arduino/hardware/archlinux-arduino/avr/boards.txt` in the distribution package. Note that some of them (notably [FTDI](https://en.wikipedia.org/wiki/FTDI) ones) are not unique to the Arduino platform. Using the `serial` attribute is a good way to distinguish between various devices.

### Error opening serial port

You may see the serial port initially when the IDE starts, but the TX/RX leds do nothing when uploading. You may have previously changed the baud rate in the serial monitor to something it does not like. Edit `~/.arduino/preferences.txt` so that `serial.debug_rate` is a different speed, like 115200.

### Working with Uno/Mega2560

The Arduino Uno and Mega2560 have an onboard USB interface (an Atmel 8U2) that accepts serial data, so they are accessed through `/dev/ttyACM0` created by the cdc-acm kernel module when it is plugged in.

The 8U2 firmware may need an update to ease serial communications. See [\[2\]](https://forum.arduino.cc/t/easy-to-brick-arduino-uno-on-linux/47039) for more details and reply #11 for a fix. The original Arduino boards, where you can find an image explaining how to get your Uno into DFU, are now in a read-only state. If you do not have an account to view the image, see [\[3\]](https://www.scribd.com/doc/45913857/Arduino-UNO).

You can perform a general function test of the Uno by putting it in loopback mode and typing characters into the Arduino serial monitor at 115200 baud. It should echo the characters back to you. To put it in loopback, short pins 0 -> 1 on the digital side and either hold the reset button or short the GND -> RESET pins while you type.

### Not recognizing USB port with Mega2560 cheap Chinese clones

Try installing its driver: [i2c-ch341-dkms](https://aur.archlinux.org/packages/i2c-ch341-dkms/) (AUR).

### Fails to upload: programmer is not responding

Changing the processor setting from `ATmega328P` to `ATmega328P (Old Bootloader)` (see Tools->Processor in Arduino IDE) may help with upload failures.

### Serial port conflict with brltty

If the serial port for the Arduino is not visible at `/dev/ttyUSB*`, and the [journal](Systemd/Journal.md) contains the following when the device is connected:

```
usb 3-1: usbfs: interface 0 claimed by ch341 while 'brltty' sets config #1
ch341-uart ttyUSB0: ch341-uart converter now disconnected from ttyUSB0
```

Then you may need to uninstall the [brltty](https://archlinux.org/packages/?name=brltty) package. See [\[4\]](https://forum.manjaro.org/t/cant-connect-serial-port-error-ch341-uart-disconnected-from-ttyusb0/87208) for more details.

### Failure to upload with Nano RP2040 Connect

If your upload fails with:

```
Failed uploading: uploading error: exit status 1
```

You have skipped [#Accessing serial](Arduino.md#accessing-serial): follow its directions to allow read/write access to the serial port to users.

## See also

- [Official website](https://www.arduino.cc/)
- [IDE v2 Getting Started Guide](https://docs.arduino.cc/software/ide-v2/tutorials/getting-started-ide-v2)
- <https://answers.ros.org/question/9097/how-can-i-get-a-unique-device-path-for-my-arduinoftdi-device/>
