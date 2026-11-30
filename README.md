<div align="center">

# Carbon 3D (Tube IO)

**A 3D printed PC case built around carbon fiber tubes**

<img src="media/renders/open-frame-hero.jpg" width="100%" alt="Render of the open-frame build">

[**Assembly guide**](docs/ASSEMBLY_GUIDE.md) · [**Video**](#assembly-guide-video) · [**STEP files**](STEP) · [**Full builds**](STEP_Assemblies/Full%20Builds) · [**Parts and hardware**](#parts-and-hardware)

</div>

Printed PETG joints, clamps and cable ducts mount to a frame of carbon fiber tubes. The same structure
works as an open frame or closed up with magnetic glass panels. All dimensions are in millimeters, and
the geometry is published as **STEP** files that open in CAD tools and import into slicers.

## Assembly guide video

<div align="center">

<a href="https://youtu.be/bwY-k43wfYc"><img src="media/photos/side-ducts.jpg" width="80%" alt="Watch the assembly guide on YouTube"></a>

**[▶ Watch the full assembly guide on YouTube](https://youtu.be/bwY-k43wfYc)**

</div>

The [written assembly guide](docs/ASSEMBLY_GUIDE.md) follows the same chapters.

<div align="center">

<img src="media/animations/guide-01-exploded-overview.webp" width="80%" alt="Exploded view of the open-frame build">

</div>

## The open-frame build

The build shown step by step in the guide.

| | |
| --- | --- |
| <img src="media/photos/side-ducts.jpg" width="100%" alt="Cable duct side"> | <img src="media/photos/inside.jpg" width="100%" alt="Motherboard side"> |
| <img src="media/photos/studio-front.jpg" width="100%" alt="Front quarter in the studio"> | <img src="media/photos/studio-back.jpg" width="100%" alt="Rear quarter in the studio"> |
| <img src="media/photos/cooler.jpg" width="100%" alt="Cooler display and lighting"> | <img src="media/photos/corner-joint.jpg" width="100%" alt="Corner joint and radiator fan"> |
| <img src="media/renders/open-frame-cable-xray.jpg" width="100%" alt="Render: cables inside the ducts"> | <img src="media/renders/open-frame-fans.jpg" width="100%" alt="Render: front fans"> |

## The enclosed build

The same case closed up with glass panels, with a hardline water loop. These are renders.

<div align="center">

<img src="media/animations/enclosed-1-assembly.webp" width="80%" alt="Panels fitting onto the enclosed build">

</div>

| | |
| --- | --- |
| <img src="media/renders/enclosed-hero.jpg" width="100%" alt="Enclosed build"> | <img src="media/renders/enclosed-loop.jpg" width="100%" alt="Water loop"> |
| <img src="media/renders/enclosed-glass.jpg" width="100%" alt="Inside the glass"> | <img src="media/renders/enclosed-water-block.jpg" width="100%" alt="Graphics card water block"> |

## Parts and hardware

For the open-frame build. Hardware quantities were counted from the CAD model, so check them against your
own build before ordering. The [assembly guide](docs/ASSEMBLY_GUIDE.md) breaks them down by step.

| Computer | |
| --- | --- |
| Motherboard | NZXT N7 B550 |
| Processor | AMD Ryzen 7 5800X3D |
| Graphics card | ASUS TUF RTX 4070 Ti |
| Cooling | NZXT liquid cooler with display, 3 Corsair LL120 radiator fans |
| Power supply | Corsair RM850x |
| Basement | 92 mm fan, fan controller, hard drive |

| Case material | |
| --- | --- |
| Printed parts | PETG; TPU for the foot pads and hard drive bumpers |
| Frame | Carbon fiber tubes, 25 mm OD: 8 at 430 mm, 4 at 130 mm |
| Motherboard tray | 3 carbon fiber tubes, 12 mm OD, 442 mm long |

| Hardware | Qty |
| --- | --- |
| M3 threaded insert, OD 5 mm, 7 mm long | 268 |
| M5 threaded insert, OD 7 mm, 8 mm long | 30 |
| M3 x 8 socket head screw | 77 |
| M3 x 8 flat countersunk screw | 99 |
| M3 x 16 socket head screw | 55 |
| M3 x 25 socket head screw | 8 |
| M5 x 30 socket head screw | 6 |
| M5 x 35 socket head screw | 24 |
| 6-32 x 1-1/4 in screw | 12 |
| 6-32 x 1/4 in screw | 10 |
| M3 washer | 17 |

Where the less obvious screws go (from the CAD sub-assemblies):

- **Mobo tray tube clamps (6):** one M5 x 30 and one M3 x 16 each.
- **Basement clamps (8):** one M3 x 25 each, fitted sideways above and below the bottom frame tubes.
- **Power supply:** four of the 6-32 x 1/4 in screws hold it to its mounts. They come with the power supply.
  The mounts bolt to the tubes with M3 x 16.

**Tools:** soldering iron (for the inserts), hex keys, screwdriver, medium-strength threadlocker, scissors,
and a wood block to back thin walls.

## What is in the files

| Folder | Contents |
| --- | --- |
| `STEP/` | Individual parts, in the same folder structure as the Inventor project. A part with several configurations (iPart members or model states) has one file per configuration, named `Part - Configuration.step`. |
| `STEP_Assemblies/` | Sub-assemblies, one file per Level of Detail configuration, e.g. `Frame - Enclosure.step` and `Frame - Open Case.step`. |
| `STEP_Assemblies/Full Builds/` | The whole machine in each of the four main variants: enclosed or open frame, with a vertical or horizontal GPU. |
| `STEP/4_Cable Ducts/Pin Layouts/` | Cable duct sets and combs for every connector pin layout (see below). |
| `docs/` | The written assembly guide. |
| `media/` | Renders, photos and animations used on these pages. |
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

Where each connector runs in the open-frame build:

- **CPU duct** (the tall vertical run): the CPU 8-pin comb at the top, the GPU power outlet comb at the bottom.
- **Motherboard duct** (the hook): the 24-pin comb at the hook end, the SATA comb on the leg side.
- Each comb is a comb body plus comb bars: the wires sit in the body and the bars clamp them in place.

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
