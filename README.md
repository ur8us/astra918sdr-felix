# Astra918 SDR Felix

CMX918 and RP2350 SDR hardware with an RF transmit preamplifier and a removable, five-part printed enclosure.

**Revision 1.1** · [Schematic PDF](docs/astra918sdr-felix-schematic.pdf) · [KiCad project](KiCAD/astra918sdr-felix.kicad_pro) · [Print files](Enclosure/Print/) · [MIT license](LICENSE)

[Project discussion on EEVblog](https://www.eevblog.com/forum/rf-microwave/astra918-cmx918rp2350-based-receiver-0-07-to-130-mhz/) · [Firmware: ur8us/astra918sdr](https://github.com/ur8us/astra918sdr)

## Description

Felix is an all-band HF plus 40, 50 and 70 MHz QRP transceiver that can operate from USB power or an external 5–7.5 V power source. It was designed with FT8 in mind, but SSB and more complex modes, such as OFDM DRM mode B, also appear achievable through software synthesis.

Felix uses a stable 38.4 MHz temperature-compensated crystal oscillator (TCXO, Y2). J9 is the main BNC antenna connector for transmit and receive, while J6 is a separate SMA receiver input. The 10-pin AUX connector J8 (2×5, 2.54 mm pitch) also exposes balanced (symmetrical) LF/MF receiver antenna inputs.

The current output filter is optimized for the 40, 50 and 70 MHz bands. For operation at lower frequencies, use a suitable external output filter or recalculate the internal filter component values for the intended bands.

The universal [Astra918 firmware](https://github.com/ur8us/astra918sdr) provides virtual USB audio input and output interfaces for programs such as WSJT-X, together with a Kenwood-style virtual serial CAT port for radio control. A nominally 120 kHz-wide receiver I/Q stream (120 kS/s complex samples) allows programs such as SDR++ and SDR Console to monitor a wider spectrum.

Related software on GitHub:

- [Astra918 GUI controller](https://github.com/ur8us/astra918sdr-gui)
- [Astra918 source module for SDR++](https://github.com/ur8us/astra918sdr-sdrpp)
- [Astra918 source module and Linux/Wine bridge for SDR Console](https://github.com/ur8us/sdr-console-wine#astra918-over-usb)

## Revision history

| Revision | Change |
| --- | --- |
| 1 | Original relay connection polarity. |
| 1.1 | Corrected the electromagnetic relay connection polarity. This is the only circuit change relative to Rev. 1. |

## Hardware status

An experimental PCB has been built and tested with a 5 V supply, powered either through USB or the external power input. The transceiver currently delivers approximately:

| Band | RF output power |
| --- | --- |
| 8 m | 1.5 W |
| 6 m | 1 W |
| 4 m | 0.7 W |

A few FT8 QSOs have already been completed on 50 MHz.

**TODO:** Improve the output stage for higher efficiency and greater RF output power.

### Assembled board

![Assembled Astra918 SDR Felix prototype PCB](docs/images/felix-board.png)

## Enclosure views

### Assembled

![Assembled Felix enclosure](Enclosure/Felix.png)

### Exploded

![Exploded Felix enclosure and removable panels](Enclosure/Exploded.png)

## AUX connector J8 pinout

Pin numbers below follow the schematic and PCB pad numbering, not a view into the mating cable connector. Pin 1 is identified by the rectangular PCB pad.

| Pin | Signal | Connection / function |
| --- | --- | --- |
| 1 | PTT_ACTIVE_HIGH | Active-high PTT output, through FB8 |
| 3 | PTT_ACTIVE_LOW | Active-low PTT output, through FB9 |
| 5 | GND | Ground |
| 7 | PTT_OC | Open-drain PTT output from Q5, through FB10 |
| 9 | +5V_USB | USB power rail, through FB11 |
| 2 | CBN | CMX918 CBN terminal (U2 pin 3) |
| 4 | LF_MF_INN | Negative input of the balanced LF/MF antenna pair |
| 6 | GND | Ground |
| 8 | LF_MF_INP | Positive input of the balanced LF/MF antenna pair |
| 10 | CBP | CMX918 CBP terminal (U2 pin 1) |

The balanced LF/MF antenna connects between pins **4 and 8**. Pins 2 and 10 expose the separate CBN/CBP terminals.

## License

Original project contributions are released under the [MIT license](LICENSE). Imported libraries, models and fonts retain their own terms; see [third-party notices](THIRD_PARTY.md). Some pre-existing imported assets still need provenance confirmation before public release.
