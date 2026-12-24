# Astra 918 SDR · Felix

Open **Felix.FCStd** in FreeCAD. Toggle Printed, Hardware and PCB in the model tree to see the fit. The five printed parts are independent solids. **Felix.step** is the exchange assembly. Only print the five individual STLs in **Print/**. The fasteners, fan and PCB are references.

![Assembled case](Felix.png)

The body is 66 × 91 × 39 mm. With its top guard it stands 44.8 mm high. Allow additional space at both ends for the plugs and for access when removing the panels. The flat base sits at Z −8 mm. The origin is at the lower front left corner of the PCB, directly below the USB side of the board. Dimensions are in mm.

## Hardware

| Quantity | Item | Position |
|---|---|---|
| 4 | M2.5 × 35 socket screws, 0.5 thick washers, OD ≤5.7 | From the roof, through the PCB and into the base |
| 4 | M2.5 × 18 socket screws, 0.5 thick washers, OD 6 | From beneath the fan, through the roof and into the guard |
| 8 | M2.5 heat-set brass inserts, 3.5 OD × 4 long, for 3.10 pilot | Four base supports and four guard bosses |
| 1 | 5 V 5010 fan, 50 × 50 × 10, 40 × 40 screw centres | Under the 46.9 diameter top port |
| As needed | Thin compliant insulating washers, 2.7 ID and 4.2 OD | Take up the difference between the actual PCB thickness at the holes and the 1.80 post gap |

The [fan drawing](https://datasheet.octopart.com/5010H24B-CoolCox-datasheet-26422217.pdf) and [insert dimensions](https://partsbuilt.com/m2-5-heat-set-thread-insert-4mm-long-4-pack/) are examples of the intended hardware. Check your actual parts. A larger knurled insert can split these bosses. The guard has blind pilots. Check screw projection against the actual stack before applying torque. Nominal thread engagement is about 3.4 in the base and 4 in the guard.

## Printing

Use the supplied STL orientations at 100% scale. Start with PETG or ASA, 0.2 layers and four walls. Print the two small bezels first to check the actual plugs, LED leads and connector bodies, especially J9. Use a fine nozzle or a slicer with variable line width for the lettering. The case is vented and intended for dry indoor use.

- **Base** rests on its flat outside face. Keep the four insert bores clear. Test the 3.10 pilot in a small scrap of your filament before pressing the inserts.
- **Shell** prints upside down with the roof on the bed. The small channels and louvre ends bridge over short spans. Clean any brim and elephant's foot from the grooves and screw bores.
- **Front** and **Rear** print with the text up. The letters and stripes stand 0.6 above the 2.4 plate. Change colour after the plate or paint the raised faces. STL carries geometry only.
- **Guard** prints flat with its insert openings against the bed and its delta symbol facing up. Clean the four pilot entries.

## Assembly and removal

![Exploded service view, fasteners omitted](Exploded.png)

1. With the PCB removed, heat-set four inserts from the tops of the base supports and four from the flat underside of the guard. Seat them just below flush. Let them cool completely. Remove any proud plastic.
2. Place the guard above the roof and the fan below it. Fit the short screws and washers from inside the fan frame. Orient the fan for upward exhaust. Keep the wires out of the rotor and screw paths. Use a disconnect and a service loop. A suitable 5 V supply is required. No fan supply or PCB wiring change is included.
3. Set the board vertically on the base, aligning all four holes. Check that the solder tails clear the floor. Measure the board at the mounting pads and take up any play with thin soft washers above the pads. For a 1.60 board start with 0.20. The supports are hard stops. Avoid bowing the board.
4. Slide each bezel straight over its connectors and rest it on the ledge. Hold them upright. The stepped window goes over USB, both LEDs and AUX. The rear reads RX IN, DC IN and HF TX/RX when viewed from outside.
5. Lower the shell vertically. The **slotted lower post goes beside AUX**. Engage both bezel edges in their guides. Stop if anything catches. Both seams should seat by hand before inserting the screws. Start all four long screws with washers, then snug lightly in a diagonal pattern. Never use a screw to pull the halves into position.
6. To service, unplug all cables, isolate power, remove the four long screws, support the bezels and lift the hood vertically. Disconnect the fan as the service loop permits. Slide the bezels directly outward until the sockets clear, then lift the board straight up. No wall needs to flex.

## Fit basis and limitations

The 50.5 × 80 PCB has four 2.70 holes on 44.5 × 74 centres. The mount axes are 3 from each edge. The saved design passed solid and mesh checks, including straight withdrawal envelopes. Closest modelled side clearance at the relieved AUX post is 0.67. The USB body has 0.70 minimum opening clearance. These are nominal CAD results. Printer shrinkage, cable overmoulds and real component tolerances require a physical trial.

The populated KiCad STEP used the alternate model assigned to J9 because the original BNC file was missing. Its opening is 16.3 × 16.6 with clipped corners. Check the real BNC shoulder and bayonet lugs. The optional overlapping J7 was excluded. The alternate transformer model was present. Three invalid coil solids were replaced by bounding boxes for clearance. The J6 label says RX IN because the board silk and net disagree on the band. The fan geometry is illustrative. Cooling performance and RF interference have not been tested.

## Regeneration

The FreeCAD solids are generated from the adjacent parameterised Python files. Use the scripts to change dimensions. Save copies of manual edits before rebuilding. From this folder, with FreeCAD, DejaVu Sans Bold and Bold Oblique, and the project's KiCad models installed, run the following against the original board.

```bash
mkdir -p build Print
kicad-cli pcb export step --force --subst-models --no-dnp --model-report build/parts.json -o build/board.step ../KiCAD/astra918sdr-felix.kicad_pcb
# Give sandboxed FreeCAD access to D1's original STEP model.
python3 -c "import json,shutil; m,=[m for m in json.load(open('build/parts.json'))['models'] if m['ref']=='D1' and m['status']=='included']; shutil.copy(m['resolved_path'], 'build/')"
env -u DISPLAY -u WAYLAND_DISPLAY QT_QPA_PLATFORM=offscreen /snap/bin/freecad "$PWD/assembly.FCMacro"
env -u DISPLAY -u WAYLAND_DISPLAY QT_QPA_PLATFORM=offscreen /snap/bin/freecad.cmd -c "exec(open('verify.py').read())"
```

The macro exits its own FreeCAD process. Run it in a separate process as shown. Review build/assembly.log and the model report. If the board STEP contains an open shell for the red PTT LED (D1), the macro uses the original model listed in build/parts.json at the same placement. The verification script checks all 216 board solids and confirms that D1 sits above the green LED (D8) in both assembly files. Recheck all positions before adapting the model to a revised PCB.
