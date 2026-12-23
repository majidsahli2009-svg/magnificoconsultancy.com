# Asset guide
All pictures and films on this site were made for Magnifico. Nothing is stock and nothing comes from another company. They are computer-generated, the site says so, and they do not show a real project.

## Main film
| File | Use | Specification |
|---|---|---|
| `assets/video/hero-engineering.mp4` | Home page, first screen | 1920 × 1080, H.264, no sound, 12 to 15 s, loop, 12 MB at most |
| `assets/video/hero-engineering.webm` | Same film for browsers that prefer VP9 | Same picture, VP9 |
| `offshore` picture | Shown before the film starts, on phones, with data saver and with reduced motion | See below |

The frames are rendered at 1280 × 720 and enlarged to 1920 × 1080. Platform, fabrication hall, bridge, digital model, then the platform again, so the loop has no visible cut.

## Technical drawings
The four capability drawings (Gantt, S-curve, delay event, data flow) and the line figure that settles into order are SVG code in `src/build.mjs` (`DRAW`, `tangle`). They weigh a few kilobytes and stay sharp at every size.

Colour rule: **orange `#FF8A3D` always means critical path or delay**, never decoration. Blue is work, cyan is actual progress, slate is the baseline.

## Pictures
Each picture exists as `NAME-640`, `-1100`, `-1600` and `-2400` in AVIF and WebP, one JPG at 1100, and `og-NAME.jpg` (1200 × 630) for shared links. All are 16:9.

| Name | Shows | Main use |
|---|---|---|
| `offshore` | Platform at sea in the evening | Home, oil and gas |
| `twin` | The same platform as a digital model | Technology, digital service |
| `room` | Planning room with a programme on the wall | Project controls |
| `control` | Planned and actual progress curves | Reporting, planning |
| `digital` | Tower turning into its model | Digital engineering |
| `bridge` | Cable-stayed bridge under construction | Infrastructure |
| `highrise` | Concrete tower with cranes | Buildings |
| `plant` | Columns, vessels and pipe rack | Energy |
| `fabrication` | Steel frame in a workshop | Industrial fabrication |
| `mep` | Service corridor with pumps and pipes | MEP |
| `fitout` | Office during fit-out | Fit-out |

## Other files
| Folder | Content |
|---|---|
| `assets/video/stories/` | 12 short upright films with a cover picture each |
| `assets/logos/` | Logo mark for the header, icon for phones |
| `assets/fonts/` | Manrope, Inter, IBM Plex Mono. Open Font License, hosted here |
| Root: `logo.png`, `archivo.woff2` | Used by the weekly LinkedIn task. Do not delete |

## Names
Small letters, words joined with `-`, content first and size last: `bridge-1600.webp`. No dates, no client names.

## Make the pictures again
```bash
pip install bpy
python3 src/render/render.py still bridge OUT/bridge.png 1920 1080 48
python3 src/images.py OUT bridge
```
The scenes are in `src/render/scenes.py`. A still takes a few minutes on a normal computer.

## Colours of the pictures
Dark navy shadows near `#071525`, warm light only from lamps and the sunset, blue `#168CFF` and cyan `#55D6E8` only for digital models. Keep new pictures in this style.

## Pictures that would make the site stronger
1. A portrait of the founder, if they want to be shown.
2. Photographs of Magnifico's own work, with the client's written permission.
3. Screenshots of real Primavera P6 or Power BI files, with all client data removed.
Do not use photographs from a previous employer's projects.
