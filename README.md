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

## Explore the project

| Path | Contents |
| --- | --- |
| [KiCAD/](KiCAD/) | Revision 1.1 schematic, PCB, local custom libraries and 3D models |
| [Schematic PDF](docs/astra918sdr-felix-schematic.pdf) | Four vector pages: overview, CMX918, RP2350A and TX preamplifier; zoom without pixelation |
| [Enclosure/Felix.FCStd](Enclosure/Felix.FCStd) | Editable FreeCAD assembly |
| [Enclosure/Felix.step](Enclosure/Felix.step) | Exchange assembly, including reference hardware and PCB |
| [Enclosure/Print/](Enclosure/Print/) | Base, Shell, Front, Rear and Guard, each as FCStd, STEP and oriented STL |
| [scripts/felix.py](scripts/felix.py) | Portable launcher, PDF export, board export and enclosure regeneration |
| [THIRD_PARTY.md](THIRD_PARTY.md) | Attribution, separate library licenses and provenance limitations |

## Open and reproduce

Use Python 3.10+ and KiCad **10.99 nightly** with its standard symbol and footprint libraries installed. The export workflow was prepared with **10.99.0-bp.17.3**; older stable releases may not read these files. The model-report option used below requires the Backplane KiCad runtime. On first KiCad launch, initialize the default global symbol and footprint tables. Project tables use project-relative paths for custom libraries and KiCad path variables for installed standard libraries.

The launcher detects standard library installations on Linux, Windows and macOS. For a custom installation, set `FELIX_KICAD_LIBRARY_DIR` to the directory containing `symbols/` and `footprints/`.

Open the project through the launcher to resolve the board's legacy versioned 3D-model variables to the bundled models:

```sh
python scripts/felix.py open
```

If KiCad is not on PATH, pass `--kicad` with its executable path. Close an existing KiCad manager process before launching so the new process receives the model paths. Alternatively, in KiCad's Configure Paths set `KICAD10_3DMODEL_DIR` and `KICAD9_3DMODEL_DIR` to the absolute path of this checkout's `KiCAD/models` directory. No machine-specific paths are stored in the repository's library tables. If using a newer KiCad major version, define `KICAD10_SYMBOL_DIR` and `KICAD10_FOOTPRINT_DIR` to point to that installation's standard symbols and footprints.

The bundled stock models have checksums in [the model manifest](KiCAD/models/manifest.json). J9 uses the already-assigned LEMO model as an approximate BNC envelope; TR1 uses the supplied `transformer2.step`. The old unavailable BNC and transformer candidate paths remain in the board's metadata, but are not required for the selected export. These proxies are not proof of fit. Archived reference-library datasheet links may point to upstream machines; see the attribution notes.

### Schematic PDF

```sh
python scripts/felix.py pdf
```

This exports every sheet in color on white, preserves vector lines and hierarchical links, and updates the PDF linked above. Dense source labels and existing schematic overlaps remain design-review items; zoom the vector PDF when inspecting them.

### AUX connector J8 pinout

Pin numbers below follow the schematic and PCB pad numbering, not a view into the mating cable connector. Pin 1 is identified by the rectangular PCB pad.

| Pin | Signal | Connection / function |
| --- | --- | --- |
| 1 | PTT_ACTIVE_HIGH | Active-high PTT output, through FB8 |
| 2 | CBN | CMX918 CBN terminal (U2 pin 3) |
| 3 | PTT_ACTIVE_LOW | Active-low PTT output, through FB9 |
| 4 | LF_MF_INN | Negative input of the balanced LF/MF antenna pair |
| 5 | GND | Ground |
| 6 | GND | Ground |
| 7 | PTT_OC | Open-drain PTT output from Q5, through FB10 |
| 8 | LF_MF_INP | Positive input of the balanced LF/MF antenna pair |
| 9 | +5V_USB | USB power rail, through FB11 |
| 10 | CBP | CMX918 CBP terminal (U2 pin 1) |

The balanced LF/MF antenna connects between pins **4 and 8**. Pins 2 and 10 expose the separate CBN/CBP terminals.

## Hardware

| Quantity | Item | Position |
|---|---|---|
| 4 | M2.5 × 35 socket screws, 0.5 thick washers, OD ≤5.7 | From the roof, through the PCB and into the base |
| 4 | M2.5 × 18 socket screws, 0.5 thick washers, OD 6 | From beneath the fan, through the roof and into the guard |
| 8 | M2.5 heat-set brass inserts, 3.5 OD × 4 long, for 3.10 pilot | Four base supports and four guard bosses |
| 1 | 5 V 5010 fan, 50 × 50 × 10, 40 × 40 screw centres | Under the 46.9 diameter top port |
| As needed | Thin compliant insulating washers, 2.7 ID and 4.2 OD | Take up the difference between the actual PCB thickness at the holes and the 1.80 post gap |

The [fan drawing](https://datasheet.octopart.com/5010H24B-CoolCox-datasheet-26422217.pdf) and [insert dimensions](https://partsbuilt.com/m2-5-heat-set-thread-insert-4mm-long-4-pack/) are examples of the intended hardware. Check your actual parts. A larger knurled insert can split these bosses. The guard has blind pilots. Check screw projection against the actual stack before applying torque. Nominal thread engagement is about 3.4 in the base and 4 in the guard.

## License

Original project contributions are released under the [MIT license](LICENSE). Imported libraries, models and fonts retain their own terms; see [third-party notices](THIRD_PARTY.md). Some pre-existing imported assets still need provenance confirmation before public release.
