#!/usr/bin/env python3
"""Materialize Roboto Flex static instances for the Sarasa build.

Downloads the Roboto Flex variable font (Google Fonts, OFL), pins ALL 13 fvar
axes to produce 10 static weights (5 weights x upright/italic), and writes them
to <sarasa-repo>/sources/RobotoFlex/RobotoFlex-<Style>.ttf.

Usage: run from the Sarasa-Gothic repo root (or pass the repo path as argv[1]).

Notes:
- All axes must be pinned, otherwise HVAR/VarIdxMap survive and downstream
  glyph additions explode with KeyError ('...', 'VarIdxMap').
- Italic is Roboto-style oblique (slnt -10); Roboto Flex has no true italics.
- Roboto Flex's default digits are TABULAR (uniform advance); proportional
  figures live behind the `pnum` feature. We keep that native behavior.
"""
import sys, os, urllib.request

RF_URL = (
    "https://raw.githubusercontent.com/google/fonts/main/ofl/robotoflex/"
    "RobotoFlex%5BGRAD%2Copsz%2Cslnt%2Cwdth%2Cwght%5D.ttf"
)

# Sarasa style -> (wght, slnt)
STYLES = {
    'ExtraLight': (200, 0), 'ExtraLightItalic': (200, -10),
    'Light': (300, 0), 'LightItalic': (300, -10),
    'Regular': (400, 0), 'Italic': (400, -10),
    'SemiBold': (600, 0), 'SemiBoldItalic': (600, -10),
    'Bold': (700, 0), 'BoldItalic': (700, -10),
}
# Pin every remaining axis at its default (parametric axes).
PIN_COMMON = {'wdth': 100, 'opsz': 14, 'GRAD': 0,
              'XOPQ': 96, 'YOPQ': 79, 'XTRA': 468, 'YTUC': 712,
              'YTLC': 514, 'YTAS': 750, 'YTDE': -203, 'YTFI': 738}


def main():
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont

    repo = sys.argv[1] if len(sys.argv) > 1 else '.'
    outdir = os.path.join(repo, 'sources', 'RobotoFlex')
    os.makedirs(outdir, exist_ok=True)

    vf_path = os.path.join(repo, 'RobotoFlex-VF.ttf')
    if not os.path.exists(vf_path):
        print('downloading Roboto Flex variable font...')
        urllib.request.urlretrieve(RF_URL, vf_path)

    for style, (wght, slnt) in STYLES.items():
        f = TTFont(vf_path)
        pins = dict(PIN_COMMON)
        pins['wght'] = wght
        pins['slnt'] = slnt
        inst = instantiateVariableFont(f, pins, inplace=False, updateFontNames=False)
        out = os.path.join(outdir, f'RobotoFlex-{style}.ttf')
        inst.save(out)
        print(f'{style}: wght={wght} slnt={slnt} -> {out}')
    print('all instances written')


if __name__ == '__main__':
    main()
