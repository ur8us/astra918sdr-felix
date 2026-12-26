# Astra918 SDR Felix

CMX918 and RP2350 SDR hardware with an RF transmit preamplifier and a removable, five-part printed enclosure.

**Revision 1.1** · [Schematic PDF](docs/astra918sdr-felix-schematic.pdf) · [KiCad project](KiCAD/astra918sdr-felix.kicad_pro) · [Print files](Enclosure/Print/) · [MIT license](LICENSE)

[Project discussion on EEVblog](https://www.eevblog.com/forum/rf-microwave/astra918-cmx918rp2350-based-receiver-0-07-to-130-mhz/) · [Firmware: ur8us/astra918sdr](https://github.com/ur8us/astra918sdr)

## Revision history

| Revision | Change |
| --- | --- |
| 1 | Original relay connection polarity. |
| 1.1 | Corrected the electromagnetic relay connection polarity. This is the only circuit change relative to Rev. 1. |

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

### Enclosure regeneration

Install FreeCAD with both GUI and console executables. Use `--freecad` and `--freecad-console` to specify their locations; `--kicad-cli` similarly selects the exporter. Paths containing spaces are supported. The fonts are bundled, so no system font installation is required.

```sh
python scripts/felix.py enclosure --freecad FreeCAD --freecad-console FreeCADCmd
```

For the tested Linux Snap installation:

```sh
python scripts/felix.py enclosure --freecad /snap/bin/freecad --freecad-console /snap/bin/freecad.cmd
```

The script exports the current board, rebuilds in `Enclosure/build/rebuild/`, checks the five print meshes and assembly clearances, then replaces the delivered FCStd/STEP/STL files only after successful verification. Save manual CAD edits elsewhere before regenerating. Each external step has a five-minute timeout. A failure leaves scratch logs and does not install unverified results. Windows and macOS executable overrides are supported but have not been tested here.

To export only the board reference:

```sh
python scripts/felix.py board-step
```

## Electrical review status

The last revision-only save reported 61 ERC findings and 1 DRC finding. These are unresolved findings, not a clean release certification. The historical `KiCAD/ERC-review.txt` is from November 2026 and is not the current check result. Verify schematic/PCB parity, power domains, SPI wiring, relay coil/contact mapping, RF layout and exact component footprints before manufacture. Physical RF performance, thermal behavior and enclosure fit require a prototype. Firmware is not included.

## Enclosure

Open [Felix.FCStd](Enclosure/Felix.FCStd) in FreeCAD. Toggle Printed, Hardware and PCB in the model tree to see the fit. The five printed parts are independent solids. [Felix.step](Enclosure/Felix.step) is the exchange assembly. Only print the five individual STLs in [Print/](Enclosure/Print/). The fasteners, fan and PCB are references.


The body is 66 × 91 × 39 mm. With its top guard it stands 44.8 mm high. Allow additional space at both ends for the plugs and for access when removing the panels. The flat base sits at Z −8 mm. The origin is at the lower front left corner of the PCB, directly below the USB side of the board. Dimensions are in mm.

### Hardware

| Quantity | Item | Position |
|---|---|---|
| 4 | M2.5 × 35 socket screws, 0.5 thick washers, OD ≤5.7 | From the roof, through the PCB and into the base |
| 4 | M2.5 × 18 socket screws, 0.5 thick washers, OD 6 | From beneath the fan, through the roof and into the guard |
| 8 | M2.5 heat-set brass inserts, 3.5 OD × 4 long, for 3.10 pilot | Four base supports and four guard bosses |
| 1 | 5 V 5010 fan, 50 × 50 × 10, 40 × 40 screw centres | Under the 46.9 diameter top port |
| As needed | Thin compliant insulating washers, 2.7 ID and 4.2 OD | Take up the difference between the actual PCB thickness at the holes and the 1.80 post gap |

The [fan drawing](https://datasheet.octopart.com/5010H24B-CoolCox-datasheet-26422217.pdf) and [insert dimensions](https://partsbuilt.com/m2-5-heat-set-thread-insert-4mm-long-4-pack/) are examples of the intended hardware. Check your actual parts. A larger knurled insert can split these bosses. The guard has blind pilots. Check screw projection against the actual stack before applying torque. Nominal thread engagement is about 3.4 in the base and 4 in the guard.

### Printing

Use the supplied STL orientations at 100% scale. Start with PETG or ASA, 0.2 layers and four walls. Print the two small bezels first to check the actual plugs, LED leads and connector bodies, especially J9. Use a fine nozzle or a slicer with variable line width for the lettering. The case is vented and intended for dry indoor use.

- **Base** rests on its flat outside face. Keep the four insert bores clear. Test the 3.10 pilot in a small scrap of your filament before pressing the inserts.
- **Shell** prints upside down with the roof on the bed. The small channels and louvre ends bridge over short spans. Clean any brim and elephant's foot from the grooves and screw bores.
- **Front** and **Rear** print with the text up. The letters and stripes stand 0.6 above the 2.4 plate. Change colour after the plate or paint the raised faces. STL carries geometry only.
- **Guard** prints flat with its insert openings against the bed and its delta symbol facing up. Clean the four pilot entries.

### Assembly and removal


1. With the PCB removed, heat-set four inserts from the tops of the base supports and four from the flat underside of the guard. Seat them just below flush. Let them cool completely. Remove any proud plastic.
2. Place the guard above the roof and the fan below it. Fit the short screws and washers from inside the fan frame. Orient the fan for upward exhaust. Keep the wires out of the rotor and screw paths. Use a disconnect and a service loop. A suitable 5 V supply is required. No fan supply or PCB wiring change is included.
3. Set the board vertically on the base, aligning all four holes. Check that the solder tails clear the floor. Measure the board at the mounting pads and take up any play with thin soft washers above the pads. For a 1.60 board start with 0.20. The supports are hard stops. Avoid bowing the board.
4. Slide each bezel straight over its connectors and rest it on the ledge. Hold them upright. The stepped window goes over USB, both LEDs and AUX. The rear reads RX IN, DC IN and HF TX/RX when viewed from outside.
5. Lower the shell vertically. The **slotted lower post goes beside AUX**. Engage both bezel edges in their guides. Stop if anything catches. Both seams should seat by hand before inserting the screws. Start all four long screws with washers, then snug lightly in a diagonal pattern. Never use a screw to pull the halves into position.
6. To service, unplug all cables, isolate power, remove the four long screws, support the bezels and lift the hood vertically. Disconnect the fan as the service loop permits. Slide the bezels directly outward until the sockets clear, then lift the board straight up. No wall needs to flex.

### Fit basis and limitations

The 50.5 × 80 PCB has four 2.70 holes on 44.5 × 74 centres. The mount axes are 3 from each edge. The saved design passed solid and mesh checks, including straight withdrawal envelopes. Closest modelled side clearance at the relieved AUX post is 0.67. The USB body has 0.70 minimum opening clearance. These are nominal CAD results. Printer shrinkage, cable overmoulds and real component tolerances require a physical trial.

The populated KiCad STEP used the alternate model assigned to J9 because the original BNC file was missing. Its opening is 16.3 × 16.6 with clipped corners. Check the real BNC shoulder and bayonet lugs. The optional overlapping J7 was excluded. The alternate transformer model was present. Three invalid coil solids were replaced by bounding boxes for clearance. The J6 enclosure label reads RX IN. The fan geometry is illustrative. Cooling performance and RF interference have not been tested.


## License

Original project contributions are released under the [MIT license](LICENSE). Imported libraries, models and fonts retain their own terms; see [third-party notices](THIRD_PARTY.md). Some pre-existing imported assets still need provenance confirmation before public release.
