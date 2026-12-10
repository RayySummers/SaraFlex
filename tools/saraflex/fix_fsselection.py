#!/usr/bin/env python3
"""Post-process Sarasa build output: restore fsSelection / macStyle / usWeightClass.

The Sarasa-Gothic pipeline (as configured for this fork) ships fonts whose
fsSelection and macStyle are all zero. Consequences on Windows: italics are not
recognized, bold faces are unreachable, and single-font apps pick an italic
face by default. This script fixes the 10 SaraFlex SC faces in place.

Usage: python3 fix_fsselection.py <dir-with-SarasaUiSC-*.ttf>
"""
import sys, glob, os
from fontTools.ttLib import TTFont

# build style name -> (style descriptor, usWeightClass)
STYLE_MAP = {
    'Regular': ("Regular", 400), 'Italic': ("Italic", 400),
    'Bold': ("Bold", 700), 'BoldItalic': ("Bold Italic", 700),
    'ExtraLight': ("Regular", 200), 'ExtraLightItalic': ("Italic", 200),
    'Light': ("Regular", 300), 'LightItalic': ("Italic", 300),
    'SemiBold': ("Regular", 600), 'SemiBoldItalic': ("Italic", 600),
}

def fix(path):
    base = os.path.basename(path).replace('SarasaUiSC-', '').replace('.ttf', '')
    style, weight = STYLE_MAP[base]
    italic = 'Italic' in style
    bold = 'Bold' in style
    f = TTFont(path)
    os2 = f['OS/2']
    fs = 0
    if italic:
        fs |= 0x01            # ITALIC
    if bold:
        fs |= 0x20            # BOLD
    if not italic and not bold:
        fs |= 0x40            # REGULAR
    fs |= 0x80                # USE_TYPO_METRICS
    os2.fsSelection = fs
    os2.usWeightClass = weight
    f['head'].macStyle = (1 if bold else 0) | (2 if italic else 0)
    f.save(path)
    print(f'{base:22s} fsSelection=0x{fs:02x} usWeightClass={weight}')

def main():
    d = sys.argv[1] if len(sys.argv) > 1 else 'out/TTF'
    files = sorted(glob.glob(os.path.join(d, 'SarasaUiSC-*.ttf')))
    if not files:
        sys.exit(f'no SarasaUiSC-*.ttf found under {d}')
    for p in files:
        fix(p)
    print(f'fixed {len(files)} fonts')

if __name__ == '__main__':
    main()
