# Atelier for wasp-os

15 free 24-hour watch faces for 240 × 240 colour screens. Each is a compact drawing in the same MicroPython module. It repaints on a minute change or after switching faces. Continuous animation is omitted to limit display traffic. This is a preview release, tested with a drawing harness and not yet on physical hardware.

![The fifteen clock faces in selection order, simulated at 10:08](preview.png)

## Choose the archive

[Download the preview](https://github.com/Norulab/wasp-os/releases/tag/atelier-v0.1.0). Use this only on a watch already running wasp-os. Neither archive installs firmware. From a matching wasp-os checkout with Bluetooth transfers configured, check the MPY version first. Add `--device ADDRESS` if you have multiple watches nearby.

    tools/wasptool --eval "getattr(__import__('sys').implementation, '_mpy', getattr(__import__('sys').implementation, 'mpy', 0)) & 255"

* **5** with wasp-os v0.4: choose **Atelier-wasp-os-v0.4-MPY5.zip**. The build uses the v0.4 MicroPython revision 048bb2da with `mpy-cross -mno-unicode -march=armv7m`.
* **6** with the newer wasp-os tree (tested API at 79e2a3a): choose **Atelier-wasp-os-MPY6.zip**. The build uses MicroPython d194d0e5 with `mpy-cross -march=armv7m`.
* For a different result, or InfiniTime, do not upload either archive.

## Try it for one session

Extract the selected ZIP. Replace /path/to/Atelier with its directory. Check for existing files of the same name before uploading.

    tools/wasptool --binary --upload /path/to/Atelier/atelier.mpy --as atelier.mpy
    tools/wasptool --binary --upload /path/to/Atelier/ateliercfg.py --as ateliercfg.py
    tools/wasptool --eval "__import__('ateliercfg').start(13)"

This opens Banquise. Tap the left or right side to change style. Alternatively run the last command again with a number from 1 through 15. Use the command on watches without touch coordinates. Face selection lasts until reboot. No startup files or saved preferences are modified.

| Number | Design | Reading |
| --- | --- | --- |
| 1 | Quai 08 | Split railway panels |
| 2 | Semaine | Seven progress bars starting on Monday |
| 3 | En marge | Date in the left margin |
| 4 | Balise | Radar marker follows the minute |
| 5 | Plein jour | Outer 24-hour pointer |
| 6 | Magnétique | Two rows of tiles |
| 7 | Siq | Caravan advances once a minute |
| 8 | Palmette | Dark hour and red minute hands |
| 9 | Motel 59 | Neon lettering |
| 10 | Échappée | Hours on red and minutes on blue |
| 11 | Éclisse | Light hour and red minute hands |
| 12 | Impulsion | The peak advances over the minute digits |
| 13 | Banquise | An orca dives deeper during the hour |
| 14 | Bauhaus | Minutes inside the blue block |
| 15 | Ligne de fuite | Digital time over a striped sunset |

Restore the previous clock without rebooting:

    tools/wasptool --eval "__import__('ateliercfg').stop()"

The uploaded modules remain available for the next session. Source and scripts are distributed under LGPL-3.0-or-later. See COPYING and COPYING.LGPL at the repository root or inside each ZIP.
