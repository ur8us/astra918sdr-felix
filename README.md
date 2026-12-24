# Astra918 SDR Felix schematic

Open `astra918sdr-felix.kicad_pro` in KiCad 11 nightly. The top-level schematic links two sheets:

- `CMX918.kicad_sch` is a copy of the original CMX918 add-on schematic. Components and net connectivity were checked against the source export.
- `RP2350A.kicad_sch` is Raspberry Pi's RP2350A minimal-board reference schematic, with references renumbered by 1000 to avoid clashes. It includes QSPI flash, clock, regulator, decoupling, inductor, USB, debug and headers. The GPIOs are not connected to the CMX918. The reference headers, mounting holes and USB/power input remain for later design decisions.

The sheets share the global GND net. Their other supply nets are not deliberately connected; decide the system power architecture and GPIO pin assignments before integrating them. Do not treat the design as ready for manufacture: review component choices, electrical interfaces, power domains and physical layout. The copied reference's USB-powered regulator and connectors are examples, not a completed power plan for the combined device.

The RP2350A reference is from https://datasheets.raspberrypi.com/rp2350/Minimal-KiCAD.zip, Raspberry Pi RP2350A minimal design R4-S1. Its license is included in `RP2350-reference-LICENSE.txt`. The project-local `rpi-symbols-*.kicad_sym` files were extracted from its embedded schematic symbols, and `RPI_COMPILED.pretty` was extracted from its reference PCB. These have been included so the symbols and footprints are available locally. Standard-library entries in the library tables point to this machine's `/usr/share/kicad-nightly` installation and may need adjustment if the project is moved.

`ERC-review.txt` records the current electrical rule check: 10 errors and 2 warnings. On the CMX sheet, the original contains an unconnected crystal Y2 and power-drive flags to review. The reference sheet reports two power-drive flags, tied regulator output pins, and two off-grid warnings. A power-drive warning alone does not prove a rail is properly powered; examine the circuit. No ERC messages were suppressed to make this report pass. The KiCad project copied from the original already had some rule categories disabled; review those settings before final sign-off.

The schematic PDF is a convenience export. No combined PCB layout has been designed.
