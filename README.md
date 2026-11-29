# Tube IO

A carbon fiber tube frame PC build, designed in Autodesk Inventor 2024.
This repository holds the geometry as **STEP (AP214)** files, one per part, assembly and
configuration. STEP opens in every CAD tool and imports directly into slicers, so there are no STLs.

All dimensions are in millimeters.

## Layout

| Folder | Contents |
| --- | --- |
| `STEP/` | Individual parts, in the same folder structure as the Inventor project. A part with several configurations (iPart members or model states) has one file per configuration, named `Part - Configuration.step`. |
| `STEP_Assemblies/` | Sub-assemblies, one file per Level of Detail configuration, e.g. `Frame - Enclosure.step` and `Frame - Open Case.step`. |
| `STEP_Assemblies/Full Builds/` | The whole machine in each of the four main variants: enclosed or open frame, with a vertical or horizontal GPU. |
| `STEP/4_Cable Ducts/Pin Layouts/` | Cable duct sets and combs for every connector pin layout (see below). |
| `BOM/` | Panel sizes, an example bill of materials and the script that cleans one up. |

## Configurations

- **Frame:** enclosed (magnetic glass panels, corners, edges and IO box) or open case.
- **GPU:** vertical or horizontal mount.
- **Cooling:** open loop, AIO or air cooling.
- **Basement (PSU and storage compartment):** vertical or horizontal print orientation.
- **Radiator fan mounts, pump and reservoir mounts, glass panel sets, enclosure edges:** one file per variant.

### Cable duct pin layouts

The ducts and combs are parametric in the CPU, GPU and motherboard connector pin counts.

- `Cable Ducts CPU{8,12,16} GPU{8,12,16,24} Mobo24.step`: the full duct set for each CPU and GPU pin count, with the 24 pin motherboard connector.
- `Cable Duct Comb {8,12,16,20,24}pin.step` and `Cable Comb External {8,12,16,20,24}pin.step`: wire combs for each pin count.

## Front panel

The front panel electronics are the circuit board taken out of a 3.5" floppy bay USB and audio panel:
one USB Type-C port, two USB 3.0 Type-A ports and 3.5 mm headphone and microphone jacks.

The listing originally used is no longer available. Similar current ones:

- [M67K USB audio front panel (AliExpress)](https://www.aliexpress.us/item/3256812934983098.html)
- [3.5 inch front panel USB C hub, 10 Gbps (Amazon)](https://www.amazon.com/dp/B0CXMF6CVM)

Their boards have not been test-fitted in this design, so compare with the IO box model before printing.

## PC component models

Most vendor models of PC components (motherboard, GPU, power supply, fans, pump and similar) were not
exported as separate parts. Some component geometry is still in this repository: there is a radiator STEP
file, and the GPU layout, cooling and other assemblies, including the full builds, contain component models.

## Notes

- Exported with Inventor's STEP translator. The author field in the file headers is the Windows account name used on the export machine.
- STEP carries geometry only. Parameters, constraints and the Inventor feature history are not preserved.
