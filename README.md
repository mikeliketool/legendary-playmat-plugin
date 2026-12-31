# legendary-playmat-plugin
A GIMP 3 plugin that turns your own artwork into a Marvel Legendary playmat, ready to print at Inked Gaming. It makes both of their sizes: Standard (24×14") and Oversize (28×14").

The names used in the code, menus and docs are defined in [Domain language](./docs/domain-language.md).

## Install
You need GIMP 3.2. The plugin is tested with GIMP 3.2.2 on Ubuntu 26.04.

1. Install GIMP: `sudo apt install gimp`
2. Optional: install the Percolator font, which gives the labels the Legendary look. Download it from https://fontzone.net/font-download/percolator, open the font file and click **Install**. Without it, the labels start out in another font, and you can pick any font you have.
3. Start GIMP once, then close it, so it sets up its own folders.
4. Download the plugin and link it into GIMP:
   ```sh
   git clone https://github.com/mikeliketool/legendary-playmat-plugin.git
   cd legendary-playmat-plugin
   ./install.sh
   ```
5. Start GIMP again.

GIMP runs the plugin from the folder you downloaded, so keep that folder. If you move it, run `./install.sh` again.

`install.sh` links into GIMP 3.2's folder. After an upgrade to a later version, such as 3.4, point it at the new folder: `GIMP3_DIRECTORY=~/.config/GIMP/3.4 ./install.sh`

## Create a playmat
1. In GIMP, choose **File → Create → Legendary Playmat…**
2. Choose the settings:

   | Setting | What it does |
   |---|---|
   | Mat size | 24×14 Standard or 28×14 Oversize |
   | Artwork | Your picture. It's scaled to fill the whole mat and centered, never stretched, so the edges can be cut off |
   | DPI | 150 is Inked Gaming's standard. Choose 300 only for large, sharp artwork |
   | Bleed (inches) | Extra artwork past the trim, cut off in printing. Inked Gaming needs at least 0.25 |
   | Cell opacity | How solid the white cells, City and HQ are, from 0 to 100 |
   | Label font | The font of the labels and titles |
   | Outline color | The color of the line around the text |
   | Include extra cell | The blank cell in the Oversize mat's top-left corner |

3. Click **OK**.
4. Read the message about the artwork's effective DPI. If it's under 150, the mat may print blurry, so use a larger picture.
5. Choose **File → Save As…** to keep an `.xcf` copy that you can edit later.

The guides show the trim, where the mat is cut, and the safe area 0.5" inside it. Keep anything important inside the safe area. Guides don't print.

## Change a label
1. Choose the Text tool and click the label on the mat.
2. Type the new text. The outline follows it.
3. Choose the Move tool and drag the label by its letters, back to the center of its box.

## Print at Inked Gaming
1. In GIMP, choose **File → Export As…**
2. Give the file a name ending in `.png` and click **Export**. All the layers are combined in the PNG, and your mat keeps its layers.
3. Upload the PNG on Inked Gaming's page for your size: [Standard](https://www.inkedgaming.com/products/custom-playmat) or [Oversize](https://www.inkedgaming.com/products/custom-oversize-playmat).

With the default DPI and bleed, the PNG is exactly the size Inked Gaming asks for: 3675×2175 pixels for Standard and 4275×2175 for Oversize.

- **If the upload is refused:** choose **Image → Flatten Image**, export again, then undo the flatten.
- **Colors can look a little muted,** because they print in CMYK.
- **The cut isn't exact.** The finished size can vary by 1.5%.
- **Check their [Art Instructions](https://www.inkedgaming.com/pages/art-instructions)** before you order, in case they've changed.

## Without the plugin
You can also start from a finished mat and swap the picture: see [Making a playmat by hand](./docs/manual_creation.md).
