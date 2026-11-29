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

## What is not included

The PC components themselves (motherboard, GPU, power supply, fans, pump, radiator and similar vendor
models) are not published as separate parts. The full builds include simplified stand-ins for some of them.

## Notes

- Exported with Inventor's STEP translator. The author field in the file headers is the Windows account name used on the export machine.
- STEP carries geometry only. Parameters, constraints and the Inventor feature history are not preserved.
