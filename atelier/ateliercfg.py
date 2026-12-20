# SPDX-License-Identifier: LGPL-3.0-or-later
# Copyright 2026 Norulab
"""Try the collection without writing startup or face settings."""
import wasp
from atelier import AtelierApp


def start(index=1):
    if not isinstance(index, int) or not 1 <= index <= 15:
        raise ValueError('Choose an integer from 1 to 15')
    ring = wasp.system.quick_ring
    if not ring:
        raise RuntimeError('No default face')
    if isinstance(ring[0], AtelierApp):
        ring[0].face = index - 1
        if wasp.system.app is ring[0]:
            ring[0].preview()
        else:
            wasp.system.switch(ring[0])
        return
    face = AtelierApp(index - 1)
    previous = wasp.system.app or ring[0]
    try:
        wasp.system.switch(face)
        ring.insert(0, face)
    except Exception:
        wasp.system.switch(previous)
        raise


def stop():
    ring = wasp.system.quick_ring
    if len(ring) > 1 and isinstance(ring[0], AtelierApp):
        wasp.system.switch(ring[1])
        ring.pop(0)
