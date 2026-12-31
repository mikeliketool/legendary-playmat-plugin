# Making a playmat by hand
The plugin does all of this for you (see the [README](../README.md)). Without it, you can swap the picture in a finished Standard (24×14") mat.

1. Optional: install the Percolator font, as in the README. You only need it if you change the text.
2. Open `manual_creation/xmen.xcf` in GIMP, and use **File → Save As…** to save your own copy.
3. Choose **File → Open as Layers…** and pick your picture.
4. In the Layers panel, drag the new layer to just above `1689700.jpg`, the X-Men picture, so it's below all the cells, the City and the HQ.
5. Scale and move it until it covers the whole canvas.
6. Export it as a PNG, as in the README's "Print at Inked Gaming".

**Changing text:** in this mat, each text's outline is a separate layer named `outline::…`, so it doesn't follow the text. After you change a text, delete its outline layer and set the text to "Outlined and filled" in the Text tool's options instead.

The steps along the way to this mat are in `manual_creation/incremental_files`.

## Example images
The pictures in `example_images` came from HD wallpaper sites. I don't own any of them, and I'll gladly remove one or link to its creator's page if they ask.
