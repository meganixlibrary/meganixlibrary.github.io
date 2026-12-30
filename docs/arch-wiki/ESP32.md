---
title: "ESP32"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ESP32"
license: "GFDL-1.3-or-later"
categories: ["Development", "Science"]
revision: 862629
updated: "2026-01-24"
---

# ESP32

**Related articles**

- [Arduino](Arduino.md)
- [AVR](AVR.md)

[ESP32](https://en.wikipedia.org/wiki/ESP32) is a family of low-cost, energy-efficient [microcontrollers](https://en.wikipedia.org/wiki/Microcontroller) with built-in Wi-Fi and Bluetooth connectivity. Different variants use different CPU cores — for example, the Tensilica Xtensa LX6, the Xtensa LX7 dual-core, or a single-core RISC-V — and include on-chip RF components needed for wireless operation such as antenna switching, an RF balun, power amplifiers, low-noise receivers, filters and power-management circuitry.

ESP32 silicon is commonly shipped on application-specific [PCBs](https://en.wikipedia.org/wiki/Printed_circuit_board) or as development modules that expose [GPIOs](https://en.wikipedia.org/wiki/General-purpose_input/output) and various connectors; exact pinouts and features depend on the model and vendor. Designed by [Espressif](https://en.wikipedia.org/wiki/Espressif_Systems) and manufactured by TSMC on a 40 nm process, the ESP32 family is the successor to the [ESP8266](https://en.wikipedia.org/wiki/ESP8266).

## Installation

The following IDEs and toolchains are commonly used to develop for ESP32:

- PlatformIO: [Install](Help/Reading.md#installation-of-packages) [Visual Studio Code](Visual_Studio_Code.md#installation), then install the [PlatformIO](https://platformio.org/platformio-ide) extension.

- Arduino IDE: [Install](Help/Reading.md#installation-of-packages) [Arduino IDE](Arduino.md#installation)

- ESP-IDF : [Install](Help/Reading.md#installation-of-packages) [Visual Studio Code](Visual_Studio_Code.md#installation), then install the [ESP-IDF](https://marketplace.visualstudio.com/items?itemName=espressif.esp-idf-extension) extension.

### Alternative Installation Method

Install [esp-idf](https://aur.archlinux.org/packages/esp-idf/) (AUR). ESP-IDF will be installed into `/opt/esp-idf`. After installation, add this snippet to `~/.bashrc`:

```
esp() { 
  git config --global --get-all safe.directory \
    | grep -q '^/opt/esp-idf$' \
    || git config --global --add safe.directory /opt/esp-idf
  source /opt/esp-idf/export.sh
}
```

Use this snippet instead if you would like to use the alias `idf` in place of `idf.py`, complete with [command-line completion](Bash.md#tab-completion):

```
esp() { 
  git config --global --get-all safe.directory \
    | grep -q '^/opt/esp-idf$' \
    || git config --global --add safe.directory /opt/esp-idf
  source /opt/esp-idf/export.sh
  alias idf=idf.py
  eval "$(env LANG=en \
              _IDF.PY_COMPLETE=bash_source \
              idf.py \
    | sed -e 's,$1,$1.py,' \
          -e 's,idf\.py$,idf,' \
          -e 's,_idfpy_completion,_idfpy_completion2,')"
}
```

Every time you would like to use ESP-IDF in a new terminal session, call the function `esp` to enable it:

`$ esp`
```
Checking "python3" ...
Python 3.14.2
"python3" has been detected
Activating ESP-IDF 5.5
Setting IDF_PATH to '/opt/esp-idf'.
* Checking python version ... 3.14.2
* Checking python dependencies ... OK
* Deactivating the current ESP-IDF environment (if any) ... OK
* Establishing a new ESP-IDF environment ... OK
* Identifying shell ... bash
* Detecting outdated tools in system ... OK - no outdated tools found
* Shell completion ... Autocompletion code generated

Done! You can now compile ESP-IDF projects.
Go to the project directory and run:

  idf.py build
```

## Configuration

### Configure Arduino IDE

After installing the Arduino IDE, add Espressif's board package and select the correct serial port:

- Go to File > Preferences and add <https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json> to "Additional Boards Manager URLs."

- Go to Tools > Board > Boards Manager, search for "esp32", and install the "esp32" boards package by Espressif.

- Select your specific board (e.g., "ESP32 Dev Module," "ESP32S3 Dev Module," "ESP32C3 Dev Module") and the correct serial port under Tools > Board and Tools > Port.

## Troubleshooting

### First Flash/Upload Issues

- "Failed to connect to ESP32: Timed out waiting for packet header." This is the most frequent error.
  - Boot Mode: Most ESP32 boards need GPIO0 pulled low (by pressing and holding the "BOOT" button) during connection and until the upload process begins. Release the button once the upload starts.
  - Correct serial port: Double-check that you've selected the correct serial port in your IDE (Tools > Port in Arduino, or in PlatformIO's configuration).
  - Reset/Enable Sequence: Sometimes, you need to hold BOOT, then press and release EN (or RESET), and then release BOOT after the upload starts.
  - USB-to-Serial Drivers: Many older ESP32 boards use specific USB-to-serial chips (e.g., CH340G, CP2102, FTDI). Ensure you have the latest drivers installed for your chip. Newer boards (especially S2/S3 with native USB) generally don't require external drivers.
    - Resource: Search for "CP210x driver" or "CH340G driver" from Silicon Labs or WCH, respectively.
  - USB Cable Quality: Many USB cables are "charge-only" or have poor data lines. Try a different, known-good data cable. Keep the cable as short as possible.
  - Serial Port Busy: Ensure no other program (e.g., another instance of your IDE, a serial terminal, a previously crashed sketch) is using the serial port. Close Arduino's Serial Monitor if it's open.
  - Insufficient Power: Some boards (especially ESP32-CAM) require more current than a standard USB port can provide, leading to flaky uploads or brownouts. Try a powered USB hub or an external 5V power supply connected to the board's 5V pin.

## See also

- [Official website](https://www.espressif.com/)
- [ESP32 documentation](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/index.html)
- [Reddit](https://www.reddit.com/r/esp32/)
- [ESP32 Forums](https://esp32.com/)
