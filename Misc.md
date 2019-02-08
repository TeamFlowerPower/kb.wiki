# Yubikey
## Yubikey as Smartcard | Windows
1. Administrative Templates > Windows Components > Microsoft Secondary Authentification > Allow companion device for secondary authentification
2. Administrative Templates > System > Logon > Turn on convenience PIN sign-in
3. Set PIN in Settings > Sign-in options > PIN add
4. Install "YubiKey for Windows Hello"
5. Register your YubiKey in the app

# QR Codes
* Standard: ISO/IEC 18004
* Error correction
    * Series of error correction codewords which are added to the data codeword sequence.
    * Levels: `L (7%)` -> `M (15%)` -> `Q (25%)` -> `H (30%)`
        * % of restorable codewords
* Modes
    * Numeric (digits 0-9)
    * Alphanumeric (digits 0-9; letters A-Z; space,$%*+-./:)
    * “Binary“ (JIS 8-bit character set (Latinand Kana) in accordance with JIS X 0201)
    * Kanji (Chinese letters; JIS X 0208)
* Quiet Zone
    * “This is a region **4X wide which shall be free** of all other markings, surrounding the symbol on all four sides. Its nominal reflectance value shall be equal to that of the light modules.” (recommendation from ISO 18004, **X: width of a dark module**)
* Types (prefixes)
    * URL: Prefix protoclol like `https://` or `URLTO:google.com`
    * E-mail: `mailto:`
        * Add more: `mailto:holzkohlengrill@github.io?cc=users@gmail.com,guyCCed2@gmail.com&bcc=secretperson@gmail.com&subject=htmlencodedstring&body=htmlencodedbody`
    * Phone number: `tel:`
    * SMS: `sms:` or `sms:<phone-number>This:text`
    * vCard: no prefix: see [here](https://en.wikipedia.org/wiki/VCard)
    * iCal: no prefix: see [here](https://en.wikipedia.org/wiki/ICalendar#Core_object)
    * WiFi: `WIFI:T:<WPA or WEP>;S:<network ssid>;P:<password>;;`, escape (`\`) special chars

## Generation (encoding)
Install (if you prefer a GUI use `qtqr`):

```bash
$ sudo pacman -S qrencode
```

`qrencode` always generates RAW data qr codes. In order to get certain types (phone numbers, vcards, ...) just add a prefix like:

```bash
$ qrencode -o qrcode.png 'tel:'
```

## Readout (decoding)
![james bond qr code](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAABIgAAASIAQMAAABC4maAAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAGUExURQAAAP///6XZn90AAAAJcEhZcwAADsMAAA7DAcdvqGQAAAjwSURBVHja7d09chu5EgBgsBgo5BF4FB1NOpqOwiMoVKAidj2cJrrBkXf31XPC+TrxmMTPB8tJVzdGbSPe+rW1l/4r3n/9/fbY+3drp94/Wlse5ziso25zbgMjXtfp519/XseK1/bvgoiIiIiIiIiIiIjoCUXHnuPyS9TH6ofxl++x+t/xuTK+lo2CflkPVAf+/bh8dB6MGXeLDyIiIiIiIiIiIiKiPYmW1W+Pl5EdXdY9Y2QaGHEop/haPnu7e1vPj5Ed9ThFz/u0lFERERERERERERERERGl7Ghro42I5OpjDFyyo8jCriWNIiIiIiIiIiIiIiIimkR9LcC0wiir90iJIs6DHq1iqYHsPPWhERERERERERERERHtW5TiMtKbyyjABCPRY8lWCjBtPdBp/eg7HoOcjvvf+9iIiIiIiIiIiIiIiP5n0UOkekU8fqxNVqfpMd0XqY+f5RTxeHlc/F8FEREREREREREREdHTifo/x9c68CHTeV2/rddAZlFfT9FHBaSNOQ9BRERERERERERERLQLUYqY9DZVUKJSc2eUos12nAYjtWu1kRKdx0u6LmUOEREREREREREREdEuRb1cEon5NdMZj4cyJxVgTuNAVdTWgSkua+r1GERERERERERERERETyuKj6e8ZJrUe+4Am7vG2tQMlua0ubrTpjltSZS2/mGIiIiI/M8mIiIiIiJ6btH3yGW+1wpKK6vXrrHIjhbcdSPTKRlVi8cRd3p6YTARERERERERERER0V5FsdElf5lXT1G6xlJ55oaLZrCPUYCp0zdxowxERERERERERERERLQHUUSa9D6ylniPcBuT+pT0xG36lCjd5yRRHHd+hfHtcfnzs2RURERERERERERERET/b1Fto0rFkEgx5g6uNvKXWuOItGRuzGpFVN+91Up1hoiIiIiIiIiIiIhoF6JUF+k5tkWnMiaJ0t2PklzdY8gSvX5LRERERERERERERLQjUYljyXT6eKVW1HFujVn9h/iaReUUG5dR7tWdrR4tIiIiIiIiIiIiIqJnFpUlv8eStZgSbV+fg54YNaJS8zHdF/kuK6Z9Ik5ERERERERERERERLsUbVwyWeKha2xUd7aqLstGNY2KMlCkXvW4rdCJiIiIiIiIiIiIiHYhKpnOQzEl/TaQJVLXWHqnb6JfSnYUkW7TlzLQoZyciIiIiIiIiIiIiGhHopKXHMeSLyXp+dgURSyZzrU83gbGnFS0SdnRe54+ViQiIiIiIvJTIyIiItqHqD82g13LyI2uscBd4wrKe056Ej0YraRerWRhMXA9BRERERERERERERHRbkR9auxKcYhv55JO+jZE9TJLnOIW84qRen21OYiIiIiIiIiIiIiI/oRoZAFTLlL3jFzktddIdz/6mF5zkdfp25fH6aM6Q0RERERERERERES0J1G9nb7EXLroj6Lrxpzy6Y+nmOM+kIiIiIiIiIiIiIhoF6JSTDn+tFGbSjpxikPJjn6s1ESh51Je0pUek5aIiIiIiIiIiIiIaD+idF8k3V3fwJ36Q3ytadS9a2zZ6J7pROpVGDHwOl7DNWVHRERERERERERERERPLurr/BAlxnncNH/NuVNvU9Ts6G1oU3Y0br20YKTsKB2XiIiIiIiIiIiIiGgXoofnEksC0ybv1sDfz/kY9I1fKpLilYiIiIiIiIiIiIhoT6L0fJ5eu3u/Tb/EQwFmvNO3zVddIqK6E9lRegVYWvz7Rx0RERERERERERER0dOKthu7Eq6NUsvrOj822lj9Fh9FVI67Uak5luMSERERERERERER+X+0F1FfN1o6wO5dY+WdwHdRzC+/8aRutJFGHcfAW6TLLOmMRERERERERERERER/QNRHLJNqjhCP84WP46h8RF3kUOZ8zhvF9PlifDouEREREREREREREdHeRKmj6jyEl2l+Wr2X7CgGRhw2ThGp13s+RYuMioiIiIiIiIiIiIhob6KN+OcEZlxjD1H74WLJsTz2UamJk996wdrvg4iIiIiIiIiIiIjoaUWv/SFSdhRtX5/pSsc6J73I96skV3EDJYku08DryI76vDgRERERERERERER0ZOLjjE/4qeqS58f05JpoyX/OZUVW55zj/J636wgIiIiIiIiIiIiItqVKBq7+rR6xL08s1GpeZt2+xyMzzL9/YdOs5a6xoiIiIiIiIiIiIiIdiJK89PIhHvd3GijUtPW6fNVl9s+lyJIt/bLQCIiIiIiIiIiIiKivYhuUZKetHobbV81ohaTOsD6VKk5po3Gii8r7lBEoSAiIiIiIiIiIiIi+gOi7Uirv8yrL18tucg9aZlfj/VwivlAIfpaD/S90ddFRERERERERERERPS8ovETuEf8BC6jdNHXf9hWSiRRF0nZ0aXURdKJxzt9Dxtz0st/iToRERERERERERHRHkRLzJlSulN+KD1avSSTc49WmhPf1jTsPJZJlZo+zkhEREREREREREREtBfRnPT0kh3Nk/pYfdnoMM+pA9Piyyku69yXctzzEP0aSERERERERERERES0D1Ga38vINq6kv65Vl9PEu7bHmCs16TLLZdyJmeOYsiMiIiIiIiIiIiIiov2I5o1efjM/CjAhivTma/3+MPehfeR9rnNL2qUoiIiIiIiIiIiIiIh2IdqIt2n1XqourRRgotTynjOqlB0dSwPZeZwiBv5wg4WIiIiIiIiIiIiI6OlFD2/cKlfor7F3DJwznVayo9gzlWf66DQ7j/d+tZIdLRFziIiIiIiIiIiIiIj2Ioqb9cdN0cvm6m1kRyliz1MZmE5ersfcY/nqM40kIiIiIiIiIiIiIvrzous86XX0Tr1O10B+ew99wp3HSec53+mOCRERERERERERERHRrkVL3LOjsVja6BAf/b5Hq40urLcfainfv6+LEBERERERERERERE9oyjFZUyKCFy9ZHJ6rMW8jGU+S19XWTzFHVf+XYiIiPzUiIiIiIiIiHYheohZdIu00PjwXmp5z4lSipsoNZ2lgeW6Sa7UEBERERERERERERE9uaj3vwBJ4qK4ApO/FAAAAABJRU5ErkJggg==)

```bash
$ zbarimg james-qr.png
QR-Code:BEGIN:VCARD
VERSION:2.1
N:James Bond
TEL;HOME;VOICE: 0800 789 321
EMAIL:james@sis.gov.uk
ORG:SIS
TITLE:Intelligence Officer
BDAY:19201111
ADR:85 Albert Embankment, London SE1 7TP, UK
URL:https://sis.gov.uk
END:VCARD
scanned 1 barcode symbols from 1 images in 0.33 seconds
```

## Additional Ressources:
* [QR prefixes/types](https://github.com/zxing/zxing/wiki/Barcode-Contents)
* [~~Size and payload table~~ (no longer available)](http://www.denso-wave.com/QRCode/en/vertable1.html)
* [Printing + size](https://web.archive.org/web/20180421080614/http://www.qrcode.com/en/howto/cell.html)
* [Capacity + versions](https://www.qrcode.com/en/about/version.html)
