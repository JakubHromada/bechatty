# Cuts the Newsreader and Albert Sans variable fonts to Latin + Polish woff2 files.
# Usage: python scripts/fonts/subset-fonts.py <source-folder> src/assets/fonts
# See scripts/fonts/README.md.
import io
import os
import sys

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

src, out = sys.argv[1], sys.argv[2]

UNICODES = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [
    0x104, 0x105, 0x106, 0x107, 0x118, 0x119, 0x141, 0x142, 0x143, 0x144,   # Ą ą Ć ć Ę ę Ł ł Ń ń
    0x15A, 0x15B, 0x179, 0x17A, 0x17B, 0x17C,                               # Ś ś Ź ź Ż ż
    0x2013, 0x2014, 0x2018, 0x2019, 0x201A, 0x201C, 0x201D, 0x201E,         # – — ‘ ’ ‚ “ ” „
    0x2022, 0x2026, 0x2039, 0x203A, 0x20AC, 0x2122]                         # • … ‹ › € ™

JOBS = [
    ('Newsreader.ttf',        'newsreader-roman.woff2',  {'wght': (400, 700)}),
    ('Newsreader-Italic.ttf', 'newsreader-italic.woff2', {'wght': (400, 700)}),
    ('AlbertSans.ttf',        'albertsans-roman.woff2',  {'wght': (400, 800)}),
    ('AlbertSans-Italic.ttf', 'albertsans-italic.woff2', {'wght': (400, 800)}),
]

for name, target, axes in JOBS:
    font = instancer.instantiateVariableFont(TTFont(os.path.join(src, name)), axes)
    # reload from bytes: the subsetter fails on the instancer's lazily loaded gvar table
    buf = io.BytesIO()
    font.save(buf)
    buf.seek(0)
    font = TTFont(buf, lazy=False)

    opts = subset.Options()
    opts.flavor = 'woff2'
    opts.hinting = False
    opts.layout_features = ['*']
    opts.name_IDs = ['*']
    opts.notdef_outline = True
    subsetter = subset.Subsetter(opts)
    subsetter.populate(unicodes=UNICODES)
    subsetter.subset(font)

    font.flavor = 'woff2'
    path = os.path.join(out, target)
    font.save(path)
    print(target, round(os.path.getsize(path) / 1024), 'KiB')
