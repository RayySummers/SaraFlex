# SaraFlex

**SaraFlex** — a [Sarasa-Gothic](https://github.com/be5invis/Sarasa-Gothic) fork with **Roboto Flex** as the Latin half (CJK stays Source Han Sans SC). Prebuilt fonts: see [Releases](https://github.com/RayySummers/SaraFlex/releases).

- **What changed from upstream**: `config.json` points the UI family at a new `RobotoFlex` latin group; `tools/saraflex/` holds the Roboto Flex instancer plus a post-build `fsSelection` fixer. Everything else is upstream and untouched.
- **Status**: personal/for-fun project — SC only, 10 styles, optical size fixed at 14; not tracking upstream's full variant matrix.
- Fonts ship under **OFL 1.1** — see [LICENSE](LICENSE).

> **AI disclosure** — This font was built end-to-end by an AI agent. The human user set the
> requirements, made the design decisions (figure style, weight mapping, what to ship) and
> accepted each build. The engineering — rewriting the Sarasa build config, instancing Roboto
> Flex from its variable font, running the 9-hour composite pipeline, chasing down build bugs —
> was done by an AI agent. The README and build scripts were AI-assisted too.
>
> 这套字体由 AI agent 全程构建：人类用户提出需求、拍板设计决策（数字排版、字重映射、发布范围）并验收产物；配置改写、可变字体实例化、构建管线排障均由 AI 完成。

---

## Upstream README

# Sarasa Gothic (更纱黑体 / 更紗黑體 / 更紗ゴシック / 사라사고딕)

This is SARASA GOTHIC, a CJK composite font based on Inter, Iosevka and Source Han Sans.

## Note

It is highly recommended to completely remove the old version of the fonts before you install the newer version of this font. Many OSes' and softwares' caching system may have trouble when dealing with large TTC fonts.

## To build

You need [Node.js](https://nodejs.org/en/) (version 20 or newer), [AFDKO](https://github.com/adobe-type-tools/afdko) (latest) and [ttfautohint](https://www.freetype.org/ttfautohint) installed, then run:

```bash
npm install
```

after the NPM packages are installed, run

```bash
npm run build ttf
```

to build the TTF files, it would be in `out/ttf` directory.

To build TTC, type

```bash
npm run build ttc
```

instead, the files would be in `out/ttc` directory.

Please note that you will need *a lot of* memory to create TTCs, due to the huge quantity of subfamily-orthography combinations.

## What are the names?

- Style dimension
  - Latin/Greek/Cyrillic character set being [Inter](https://github.com/rsms/inter)
    - Quotes (`“”`) are full width —— **Gothic**
    - Quotes (`“”`) are narrow —— **UI**
  - Latin/Greek/Cyrillic character set being [Iosevka](https://github.com/be5invis/Iosevka)
    - Em dashes (`——`) are full width —— **Mono**
    - Em dashes (`——`) are half width —— **Term**
    - No ligature, Em dashes (`——`) are half width —— **Fixed**
- Orthography dimension
  - `CL`: Classical orthography
  - `SC`, `TC`, `J`, `K`, `HC`: Regional orthography, following [Source Han Sans](https://github.com/adobe-fonts/source-han-sans) notations.

## Mirrors

- TUNA (CN): https://mirrors.tuna.tsinghua.edu.cn/github-release/be5invis/Sarasa-Gothic
- NJU (CN): https://mirror.nju.edu.cn/github-release/be5invis/Sarasa-Gothic
