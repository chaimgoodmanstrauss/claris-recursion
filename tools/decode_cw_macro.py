#!/usr/bin/env python3
"""Decode the event records embedded in ClarisWorks paint files (1997 recurse* files).

Usage: python3 -I decode_cw_macro.py <clarisworks file> [...]

The block before the first 'DSET' zone holds records tagged b'QD' or b'p|',
each followed by a 16-byte classic Mac OS EventRecord:
  what (u16) message (u32) when (u32, ticks = 1/60 s) where.v (i16) where.h (i16) modifiers (u16)
Interpretation as a ClarisWorks document-specific recorded macro is an inference.
"""
import re
import struct
import sys

NAMES = {1: "mouseDown", 2: "mouseUp", 3: "keyDown", 4: "keyUp", 5: "autoKey", 6: "update"}

for path in sys.argv[1:]:
    b = open(path, "rb").read()
    h = b[: b.find(b"DSET")]
    print("==", path, "header bytes:", len(h))
    for m in re.finditer(rb"(QD|p\|)(?=\x00[\x01-\x06])", h):
        o = m.end()
        what, msg, when, v, hh, mod = struct.unpack(">HIIhhH", h[o : o + 16])
        print(f"  {m.group(1).decode():2s} {NAMES[what]:9s} t={when:5d} ({when/60:6.1f}s) "
              f"v={v:4d} h={hh:4d} msg={msg:#x} mod={mod:#06x}")
