# Domain language

The names this project uses in code, the GIMP menus and dialogs, and the docs. One name per concept: use these, not synonyms.

## Contexts

| Context | What it covers | Used by |
|---|---|---|
| Printing spec | Mat sizes, trim, bleed, DPI and the canvas they give | `printing_spec/`, Create |
| Layout | Where the cells go on a mat | `layout/`, Create |
| GIMP plugin | The menu commands and their dialogs | `legendary-playmat.py`, `install.sh` |

## Printing spec

| Term | Meaning | Not to be confused with | Code name |
|---|---|---|---|
| Mat | A Marvel Legendary playmat as printed. "Legendary Playmat" is its full name, used in the menu and README title | Template (the old GIMP 2 .xcf files) | `Mat` |
| Mat size | Standard (24×14") or Oversize (28×14"), Inked Gaming's two sizes, measured at the trim | Canvas size (pixels, bleed included) | `Mat.STANDARD`, `Mat.OVERSIZE` |
| Trim | The finished edge of the mat, where it's cut | Safe area | `trim_offset` |
| Bleed | Extra artwork past the trim on each side, in inches, cut off in printing | Margin | `PrintSettings.bleed` |
| DPI | Pixels per inch of the print file | PPI (Inked's word; same thing) | `PrintSettings.dpi` |
| Print settings | DPI and bleed together | | `PrintSettings` |
| Canvas | The GIMP image Create makes: trim plus bleed, in pixels | Artwork | `canvas_size`, `CanvasBox` |

## Layout

| Term | Meaning | Not to be confused with | Code name |
|---|---|---|---|
| Cell | A card-sized spot with a label, such as Mastermind | Slot, space | `Cell` |
| Extra cell | The blank cell in the Oversize mat's top-left corner, optional | | `EXTRA_CELL`, `include_extra_cell` |
| Cell opacity | How opaque the cell fills and outlines are, 0–100 | | `cell-opacity` |

## GIMP plugin

| Term | Meaning | Not to be confused with | Code name |
|---|---|---|---|
| Create | File → Create → Legendary Playmat…, which builds a new mat | | `legendary-playmat-create` |
| Artwork | The picture file the mat is printed with | Canvas, image | `artwork` |
| Label font | The font of the cell labels | | `font` |
| Outline color | The color of the outline around label text | | `outline-color` |

## Words we don't use

Each word, then the word to use instead.

- template → canvas
- PPI → DPI
- margin (for bleed) → bleed
- image or background (for the picture) → artwork
- small/large mat → Standard/Oversize
- slot → cell
