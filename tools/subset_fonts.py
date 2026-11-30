"""依網站實際用到的文字產生字型子集。

修改頁面文字後重新執行，新加入的字才會用 Noto Sans TC 顯示
（沒收進子集的字會退回系統字型）。

用法：
    pip install fonttools brotli
    python tools/subset_fonts.py <NotoSansTC[wght].ttf> <ShareTechMono-Regular.ttf>

字型原檔可從 https://github.com/google/fonts 的 ofl/notosanstc 與 ofl/sharetechmono 取得。
"""

import string
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "assets" / "fonts"
PAGES = ["index.html", "privacy/index.html"]
WEIGHT_RANGE = (500, 900)

# 全形標點與常用符號，避免日後小改文字就缺字
EXTRA_CHARS = "，。、；：？！「」『』（）《》〈〉—…・～／％＋－＝©・"


def site_text() -> str:
    """收集頁面上所有字元，再補上 ASCII 可列印字元與常用標點。"""
    text = "".join((ROOT / page).read_text(encoding="utf-8") for page in PAGES)
    return text + string.printable + EXTRA_CHARS


def build_subset(src: Path, dest: Path, text: str, weight_range=None) -> None:
    font = TTFont(src)

    options = subset.Options()
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    options.notdef_outline = True

    subsetter = subset.Subsetter(options)
    subsetter.populate(text=text)
    subsetter.subset(font)

    # 先取子集再縮小字重範圍，速度較快
    if weight_range and "fvar" in font:
        font = instancer.instantiateVariableFont(font, {"wght": weight_range})

    dest.parent.mkdir(parents=True, exist_ok=True)
    font.flavor = "woff2"
    font.save(dest)
    print(f"{dest.relative_to(ROOT)}: {dest.stat().st_size / 1024:.0f} KB")


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    noto_src, mono_src = map(Path, sys.argv[1:])

    text = site_text()
    build_subset(noto_src, FONT_DIR / "noto-sans-tc.woff2", text, WEIGHT_RANGE)
    # 等寬數字只用在數值、時間與日期
    build_subset(mono_src, FONT_DIR / "share-tech-mono.woff2", string.printable)


if __name__ == "__main__":
    main()
