# Vbot-v3-Hardware

<p align="center"><img src="assets/social_preview.png" alt="Vbot-v3-Hardware banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/Vbot-v3-Hardware/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/Vbot-v3-Hardware/actions/workflows/ci.yml)
[![Units: mm](https://img.shields.io/badge/CAD%20Units-Millimeters%20(mm)-0ea5e9)](README_MANUFACTURER.txt)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Manufacturing-ready enclosure package for a compact smart voice-AI assistant device (`v3 Rev 3.1`)** — `126.0 × 104.8 × 95.0 mm`, `2.40 mm` nominal walls, calipered **INMP441 MEMS microphone pocket** with acoustic gasket & anti-rotation ribs, and recessed SOS tactile-switch retainer.

---

## Key Mechanical Specifications (Rev 3.1)
| Parameter | Specification |
|---|---|
| **Assembled Dimensions** | `126.0 mm (W) × 104.8 mm (D) × 95.0 mm (H)` (`97.08 mm` incl. SOS plunger) |
| **Nominal Wall / Fillets** | `2.40 mm` wall · `R9.00 mm` vertical corners · `R5.00 mm` top roof fillet |
| **INMP441 Mic PCB / Bore** | Calipered `Ø13.77 mm` (`12.43 mm` flats) → `ID 14.20 / OD 18.20 × 5.50 mm` bore (`+0.43 mm` clearance) |
| **Anti-Rotation Keys** | Twin `2.00 mm` opposing ribs at 12 & 6 o'clock (`12.80 mm` inner span) |
| **Acoustic Seal Gasket** | `OD 6.0 / ID 3.6 × 2.40 mm` tall (clears all 6 front pin tips) |
| **Retention Barbs** | Twin snap barbs at `Y = 6.6..7.9 mm` (`±6.58 mm` catch behind `1.6 mm` PCB) |
| **Screen Slot Clearance** | Barrel bottom flush at `Z = 71.70 mm` (`0.00 mm` slot intrusion) |
| **Fasteners** | `4× M2.5 × 8 mm` (or `10 mm`) pan-head or socket-head screws (`2.15 mm` pilot bores) |

## Recommended Print / Fabrication Settings
- **Material & Finish:** Gloss/Silk Black PETG, PLA+, or Black ABS-like SLA resin
- **FDM Settings:** `0.20 mm` layer height (`0.40 mm` nozzle), `4` wall perimeters, `20%` gyroid infill
- **Tolerances:** `±0.15 mm` pockets/rails · `±0.10 mm` M2.5 pilot bores
- **Orientation:** Print `vbot-v3-shell-top-down.stl` roof-down (`Z = 0` on bed), `vbot-v3-base.stl` flat, and `vbot-v3-sos-retainer.stl` flat

## Package Contents (All Units: `mm`)
| File | Purpose |
|---|---|
| `vbot-v3-assembly.step` | Master 3-part solid assembly (ISO AP214 STEP) |
| `vbot-v3-assembly.obj` | Named multi-body CAD mesh assembly |
| `vbot-v3-shell-top-down.stl` | Print-ready curved shell (roof-down) |
| `vbot-v3-shell-assembled.stl` | Upright reference curved shell |
| `vbot-v3-base.stl` | Removable base (`3×` diagonal cradles + `4×` M2.5 bosses) |
| `vbot-v3-sos-retainer.stl` | SOS tactile-switch backing bridge |
| [README_MANUFACTURER.txt](README_MANUFACTURER.txt) | Full shop-floor manufacturing notes |

## Author & License
Authored by **Muhammad Zeeshan** ([GitHub](https://github.com/m-zeeshanbaitussalam)) · [MIT License](LICENSE)
