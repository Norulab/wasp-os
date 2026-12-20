# SPDX-License-Identifier: LGPL-3.0-or-later
# Copyright 2026 Norulab
"""Atelier: fifteen clocks for 240 x 240 wasp-os displays."""
import wasp
import fonts

# Each 3 x 5 digit takes five octal rows. No external font assets.
_MASK = (0o75557, 0o26227, 0o71747, 0o71717, 0o55711, 0o74717,
         0o74757, 0o71111, 0o75757, 0o75717)
_WHITE = 0xffdd
_NAVY = 0x0907
_RED = 0xf984
_BLUE = 0x11d8
_MINT = 0x4ff8
_GOLD = 0xfda5


def _pair(draw, n, x, y, scale, color, gap=0):
    for digit in (n // 10, n % 10):
        mask = _MASK[digit]
        for j in range(15):
            if mask & (1 << (14 - j)):
                draw.fill(color, x + (j % 3) * scale, y + (j // 3) * scale,
                          scale - gap, scale - gap)
        x += scale * 4


def _time(draw, h, m, y, first, second):
    _pair(draw, h, 9, y, 14, first)
    _pair(draw, m, 133, y, 14, second)
    draw.fill(second, 115, y+15, 10, 10)
    draw.fill(second, 115, y+45, 10, 10)


def _label(draw, text, y, fg, bg):
    draw.set_color(fg, bg)
    draw.set_font(fonts.sans24)
    draw.string(text, 0, y, width=240)


class AtelierApp:
    NAME = 'Atelier'

    def __init__(self, face=0):
        self.face = face % 15
        self.last = None

    def foreground(self):
        self.preview()
        wasp.system.request_tick(1000)
        wasp.system.request_event(wasp.EventMask.TOUCH)

    def preview(self):
        wasp.system.bar.clock = False
        self.last = None
        self._refresh()

    def touch(self, event):
        self.face = (self.face + (1 if event[1] >= 120 else -1)) % 15
        self.preview()

    def sleep(self):
        return True

    def wake(self):
        self._refresh()

    def tick(self, ticks):
        self._refresh()

    def _refresh(self):
        now = wasp.watch.rtc.get_localtime()
        if self.last == now[:5]:
            return
        d = wasp.watch.drawable
        f = self.face
        h, m = now[3], now[4]
        date = '{:02d}/{:02d}'.format(now[2], now[1])
        bg = _WHITE if f in (0, 2, 5, 7, 13) else _NAVY
        d.fill(bg)
        if f == 0:  # Quai 08
            _label(d, date, 20, _NAVY, bg)
            for i, value in enumerate((h, m)):
                x = i * 120 + 4
                d.fill(_NAVY, x, 61, 112, 118)
                _pair(d, value, x+7, 85, 14, _WHITE)
                d.fill(_RED, x, 119, 112, 2)
            _label(d, 'QUAI 08', 195, _NAVY, bg)
        elif f == 1:  # Semaine
            _time(d, h, m, 24, _WHITE, _WHITE)
            for i in range(7):
                x = 11 + i * 32
                n = 96 if i < now[6] else 4 + h * 4 if i == now[6] else 2
                d.fill(_BLUE, x, 120, 25, 96)
                d.fill(_GOLD if i == now[6] else _MINT, x, 216-n, 25, n)
        elif f == 2:  # En marge
            _pair(d, now[2], 8, 102, 7, _RED)
            d.fill(_RED, 65, 12, 4, 216)
            _pair(d, h, 86, 13, 20, _NAVY)
            _pair(d, m, 86, 127, 20, _BLUE)
        elif f == 3:  # Balise
            for i in range(60):
                d.polar(120, 120, i*6, 96 if i % 5 == 0 else 106, 113, 2, _MINT)
            d.polar(120, 120, m*6, 65, 114, 5, _GOLD)
            _pair(d, h, 41, 95, 10, _WHITE)
            _pair(d, m, 129, 95, 10, _MINT)
        elif f == 4:  # Plein jour
            for i in range(24):
                d.polar(120, 120, i*15, 90, 112, 8, _GOLD if 6 <= i < 18 else _BLUE)
            d.polar(120, 120, h*15+m//4, 78, 114, 4, _WHITE)
            _pair(d, h, 47, 95, 9, _GOLD)
            _pair(d, m, 130, 95, 9, _WHITE)
        elif f == 5:  # Magnetique
            _pair(d, h, 55, 9, 19, _NAVY, 3)
            _label(d, date, 107, _NAVY, bg)
            _pair(d, m, 55, 139, 19, _RED, 3)
        elif f == 6:  # Siq
            d.fill(_GOLD)
            for i in range(19):
                width = 8+abs(9-i)*4
                d.fill(_RED, 0, i*12, width, 12)
                d.fill(_RED, 240-width, i*12, width, 12)
            _pair(d, h, 45, 45, 9, _NAVY)
            _pair(d, m, 132, 45, 9, _NAVY)
            for i in range(8):
                d.fill(_RED, 90-i*3, 122+i*7, 60+i*6, 7)
            d.fill(_NAVY, 0, 174, 240, 66)
            for i in range(3):
                x = 42 + i*30 + m
                d.fill(_NAVY, x, 158, 18, 9)
                d.fill(_NAVY, x+15, 149, 4, 25)
                d.fill(_NAVY, x, 164, 3, 10)
            _label(d, date, 194, _WHITE, _NAVY)
        elif f == 7 or f == 10:  # Palmette and Eclisse
            ink = _NAVY if f == 7 else _WHITE
            if f == 7:
                for i in range(11):
                    d.line(120, 222, 10+i*22, 8, 2, _GOLD)
            else:
                d.line(15, 14, 225, 226, 11, _BLUE)
                d.line(15, 226, 225, 14, 11, _BLUE)
                for i in range(8):
                    d.polar(120, 185, i*45+m*6, 5, 23, 3, _GOLD)
            for i in range(12):
                d.polar(120, 120, 30*i, 96, 111, 5, ink)
            d.polar(120, 120, h%12*30+m//2, 0, 61, 9, ink)
            d.polar(120, 120, m*6, 0, 92, 5, _RED)
        elif f == 8:  # Motel 59
            _pair(d, h, 15, 103, 14, 0xf815, 1)
            _pair(d, m, 127, 68, 14, _MINT, 1)
            d.line(10, 88, 225, 23, 3, 0xf815)
            d.line(10, 207, 225, 142, 3, _MINT)
        elif f == 9:  # Echappee
            d.fill(_BLUE)
            for i in range(12):
                d.fill(_RED, i*20, 0, 20, 154-i*6)
            for i in range(5):
                d.line(164+i*16, 8, 149+i*16, 34, 4, _GOLD)
                d.line(14+i*16, 230, 29+i*16, 204, 4, _MINT)
            _pair(d, h, 13, 23, 18, _WHITE)
            _pair(d, m, 101, 127, 18, _WHITE)
        elif f == 11:  # Impulsion
            _pair(d, h, 64, 12, 16, _WHITE)
            x = 48 + m*143//59
            d.line(3, 139, x-37, 139, 3, _MINT)
            d.line(x-37, 139, x, 103, 3, _MINT)
            d.line(x, 103, x+37, 139, 3, _MINT)
            d.line(x+37, 139, 236, 139, 3, _MINT)
            d.fill(_RED, x-2, 103, 4, 59)
            _pair(d, m, x-42, 170, 12, 0xf815)
        elif f == 12:  # Banquise
            d.fill(0x5eff)
            d.fill(_BLUE, 0, 120, 240, 120)
            d.fill(_GOLD, 178, 21, 38, 38)
            for i in range(12):
                d.fill(_WHITE, 153-i*7, 64+i*5, 11+i*13, 5)
            d.fill(_WHITE, 0, 116, 240, 6)
            _pair(d, h, 13, 16, 17, _NAVY)
            _pair(d, m, 111, 141, 17, _WHITE)
            y = 144+m
            d.line(24, y, 82, y+9, 15, _NAVY)
            d.line(44, y-18, 54, y, 7, _NAVY)
            d.line(12, y-15, 27, y, 6, _NAVY)
            d.line(12, y+9, 27, y, 6, _NAVY)
            d.fill(_WHITE, 71, y+5, 6, 4)
        elif f == 13:  # Bauhaus
            for i in range(20):
                d.fill(_RED, i*12, 228-i*12, 12, (i+1)*12)
            d.fill(_GOLD, 22, 38, 59, 57)
            _pair(d, h, 6, 79, 16, _NAVY)
            d.polar(177, 120, m*6, 0, 57, 4, _NAVY)
            d.fill(_BLUE, 137, 89, 80, 62)
            _pair(d, m, 142, 95, 10, _WHITE)
        else:  # Ligne de fuite
            _time(d, h, m, 11, _WHITE, _MINT)
            for i in range(7):
                d.fill(0xf815, 70-i*3, 96+i*7, 100+i*6, 5)
            for i in range(-3,4):
                d.line(120+i*7, 149, 120+i*38, 238, 2, _MINT)
            d.fill(_BLUE, 70, 162, 100, 30)
            d.fill(_NAVY, 76, 168, 88, 23)
            d.fill(_RED, 42, 184, 156, 37)
            d.fill(_NAVY, 47, 190, 146, 26)
            for x in (51, 154):
                d.fill(_GOLD, x, 194, 34, 8)
        self.last = now[:5]
