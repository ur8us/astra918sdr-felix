# Third-party material

The root MIT license applies to original project contributions. It does not replace the licenses of third-party libraries or establish ownership of imported assets.

| Material | Source and terms |
| --- | --- |
| RP2350 reference schematic, extracted symbols and footprints | Raspberry Pi RP2350A minimal design R4-S1, [upstream archive](https://datasheets.raspberrypi.com/rp2350/Minimal-KiCAD.zip). Preserve [the supplied MIT notice](KiCAD/RP2350-reference-LICENSE.txt). |
| Bundled stock 3D models in `KiCAD/models/` | KiCad library contributors; copied unchanged from the installed KiCad nightly library. [Library license and design exception](KiCAD/models/LICENSE.md), CC BY-SA 4.0 with the KiCad exception. See `KiCAD/models/manifest.json` for source-relative names and SHA-256 checksums. |
| DejaVu fonts in `Enclosure/fonts/` | DejaVu font authors; [upstream copyright and license](Enclosure/fonts/LICENSE.txt). Used for raised enclosure lettering. |

## Imported assets needing provenance confirmation

The existing CMX918 source, custom `pcs` and `bnc-ant` footprints, and the standalone USB, transformer and RP2350 STEP files arrived with this project. A separate complete provenance record was not supplied. Retain their existing attribution; the MIT addition does not resolve third-party rights automatically. Confirm their origin and redistribution permission before public release.

Some extracted Raspberry Pi library fields retain historical Windows `file:///` datasheet links and embedded-model identifiers. These are upstream reference metadata, not build dependencies for the saved Felix board. Use manufacturer datasheets for part verification.
