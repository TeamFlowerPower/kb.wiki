# Resize an image
## Scale
```bash
convert input.jpg -scale 35% ../small/output.jpg
```

See also in the great [imagemagick documentation](http://www.imagemagick.org/Usage/resize/#scale).

## Add thick black border
```bash
convert -bordercolor black -border 240 input.png output.png
```
