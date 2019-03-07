# Compress PDFs via ghostscript conversion

This script will create a compressed file "output.pdf" of the original PDF handed as argument:

```bash
# compress_pdf.sh
# Usage ./compress_pdf.sh my-pdf-larger-than-the-universe.pdf
gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 -dDownsampleColorImages=true -dColorImageResolution=150 -dNOPAUSE  -dBATCH -sOutputFile=output.pdf "$@"
```
